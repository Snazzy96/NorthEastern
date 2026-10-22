"""Turn a two-host podcast script into one MP3 with ElevenLabs text-to-dialogue.

Script format: one line per turn, "SAM: ..." or "MAYA: ...". Lines starting with
# are titles/notes and are skipped. "[PAUSE]" on its own line inserts a few
seconds of silence (after quiz questions, so there's time to think while driving).

Pacing (from the 2026-10-22 research pass): v3/v4 ignore speed settings and SSML
breaks, and long requests come out rushed. So the script is rendered in small
dialogue chunks, each chunk's edge silence is trimmed, and real silence with a
little jitter goes between chunks. Inside a turn, every sentence gets its own
line, which the model reads as a breath.

Key: ELEVENLABS_API_KEY from the environment, the Windows user variable, or the
Landlord-Relay .env (Alex OK'd that 2026-10-21).

Usage:
  python build_episode.py --voices                      list voices on the account
  python build_episode.py scripts/ep01.txt out.mp3      dry run: character count only
  python build_episode.py scripts/ep01.txt out.mp3 --go actually generate (spends credits)
Options: --model eleven_v4   --tempo 0.95 (slow the final mix slightly)
"""
import hashlib
import os
import random
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import imageio_ffmpeg
import requests

API = "https://api.elevenlabs.io/v1"
MODEL = "eleven_v3"
# Voice names from the account's library; swap these to change the hosts.
VOICE_NAMES = {"SAM": "Roger", "MAYA": "UGC Hope"}  # Alex picked 2026-10-22 (sample 4)
STABILITY = 0.5  # "Natural"; 0.0 is more expressive but hallucinates more
CHUNK_CHARS = 1100
CHUNK_TURNS = 6
GAP_MS = (450, 650)  # normal handoff between chunks
GAP_AFTER_QUESTION_MS = (800, 1000)
PAUSE_SECONDS = 4
SAMPLE_RATE = 44100
FALLBACK_ENV = Path(r"C:\Users\alexa\code\Landlord-Relay\.env")
CACHE = Path(__file__).parent / "cache"  # paid chunks survive a failed run (gitignored)
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
TRIM = ("silenceremove=start_periods=1:start_threshold=-50dB,areverse,"
        "silenceremove=start_periods=1:start_threshold=-50dB,areverse")


def api_key():
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key and os.name == "nt":
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
                key = winreg.QueryValueEx(k, "ELEVENLABS_API_KEY")[0]
        except OSError:
            pass
    if not key and FALLBACK_ENV.exists():
        m = re.search(r"^\s*ELEVENLABS_API_KEY\s*=\s*(.+)$", FALLBACK_ENV.read_text(encoding="utf-8"), re.M)
        if m:
            key = m.group(1).strip().strip("\"'")
    if not key:
        sys.exit("ELEVENLABS_API_KEY not set (run: setx ELEVENLABS_API_KEY <key>)")
    return key


def voices(key):
    r = requests.get(f"{API}/voices", headers={"xi-api-key": key}, timeout=30)
    r.raise_for_status()
    return {v["name"].split(" - ")[0].strip(): v["voice_id"] for v in r.json()["voices"]}


def parse(path):
    turns = []
    for raw in Path(path).read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line == "[PAUSE]":
            turns.append(("PAUSE", ""))
            continue
        speaker, _, text = line.partition(":")
        speaker = speaker.strip().upper()
        if speaker not in ("SAM", "MAYA") or not text.strip():
            raise ValueError(f"Bad line in {path}: {raw[:80]}")
        turns.append((speaker, text.strip()))
    return turns


def breathe(text):
    """One sentence per line so the voice takes a beat between sentences."""
    return re.sub(r"([.!?])\s+(?=[A-Z\[])", r"\1\n", text)


def chunks(turns):
    """Small dialogue scenes; break at pauses, size limits, and after questions."""
    out, cur, size = [], [], 0
    for speaker, text in turns:
        if speaker == "PAUSE":
            if cur:
                out.append(cur)
            out.append("PAUSE")
            cur, size = [], 0
            continue
        if cur and (size + len(text) > CHUNK_CHARS or len(cur) >= CHUNK_TURNS):
            out.append(cur)
            cur, size = [], 0
        cur.append((speaker, text))
        size += len(text)
        if size >= 500 and text.rstrip().endswith("?"):
            out.append(cur)
            cur, size = [], 0
    if cur:
        out.append(cur)
    return out


def dialogue(key, ids, chunk, model, seed):
    body = {
        "model_id": model,
        "inputs": [{"text": breathe(t), "voice_id": ids[s]} for s, t in chunk],
        "settings": {"stability": STABILITY},
        "seed": seed,
    }
    for attempt in range(4):
        r = requests.post(
            f"{API}/text-to-dialogue?output_format=mp3_44100_128",
            headers={"xi-api-key": key, "Content-Type": "application/json"},
            json=body,
            timeout=300,
        )
        if r.ok:
            return r.content
        if r.status_code in (429, 500, 502, 503) and attempt < 3:
            time.sleep(10 * (attempt + 1))
            continue
        sys.exit(f"ElevenLabs error {r.status_code}: {r.text[:300]}")


def ff(*args):
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", *args], check=True)


def silence(path, ms):
    ff("-f", "lavfi", "-i", f"anullsrc=r={SAMPLE_RATE}:cl=mono", "-t", f"{ms / 1000:.3f}", str(path))


def render(turns, dst, ids, key, model=MODEL, tempo=None, label=""):
    """Render parsed turns to dst; returns characters sent."""
    rng = random.Random(7)
    plan = chunks(turns)
    sent = 0
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        parts = []
        for i, c in enumerate(plan):
            if c == "PAUSE":
                p = tmp / f"p{i:03d}.wav"
                silence(p, PAUSE_SECONDS * 1000)
                parts.append(p)
                continue
            # Keyed on everything that changes the audio, so a rerun only pays
            # for chunks it doesn't already have.
            sig = repr((model, STABILITY, 1000 + i, [(ids[s], breathe(t)) for s, t in c]))
            raw = CACHE / f"{hashlib.sha1(sig.encode()).hexdigest()}.mp3"
            if not raw.exists():
                CACHE.mkdir(exist_ok=True)
                audio = dialogue(key, ids, c, model, seed=1000 + i)
                raw.with_suffix(".part").write_bytes(audio)
                raw.with_suffix(".part").replace(raw)
                sent += sum(len(t) for _, t in c)
            wav = tmp / f"c{i:03d}.wav"
            ff("-i", str(raw), "-af", TRIM, "-ar", str(SAMPLE_RATE), "-ac", "1", str(wav))
            parts.append(wav)
            lo, hi = GAP_AFTER_QUESTION_MS if c[-1][1].rstrip().endswith("?") else GAP_MS
            gap = tmp / f"g{i:03d}.wav"
            silence(gap, rng.randint(lo, hi))
            parts.append(gap)
            print(f"  {label}chunk {i + 1}/{len(plan)} done")
        listing = tmp / "list.txt"
        listing.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
        Path(dst).parent.mkdir(parents=True, exist_ok=True)
        af = "loudnorm=I=-16:TP=-1.5" + (f",atempo={tempo}" if tempo else "")
        ff("-f", "concat", "-safe", "0", "-i", str(listing), "-af", af,
           "-ar", str(SAMPLE_RATE), "-b:a", "128k", str(dst))
    return sent


def main():
    args = sys.argv[1:]
    if args == ["--voices"]:
        for name, vid in sorted(voices(api_key()).items()):
            print(f"{name:20} {vid}")
        return
    model = args[args.index("--model") + 1] if "--model" in args else MODEL
    tempo = float(args[args.index("--tempo") + 1]) if "--tempo" in args else None
    src, dst = args[0], args[1]
    turns = parse(src)
    chars = sum(len(t) for _, t in turns)
    print(f"{src}: {len(turns)} turns, {chars:,} characters, {len(chunks(turns))} chunks, model {model}")
    if "--go" not in args:
        print("Dry run. Add --go to generate.")
        return
    key = api_key()
    lib = voices(key)
    missing = [n for n in VOICE_NAMES.values() if n not in lib]
    if missing:
        sys.exit(f"Voices not on account: {missing}. Run --voices and edit VOICE_NAMES.")
    ids = {spk: lib[name] for spk, name in VOICE_NAMES.items()}
    render(turns, dst, ids, key, model, tempo)
    print(f"Wrote {dst} ({Path(dst).stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
