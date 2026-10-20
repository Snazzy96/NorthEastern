"""Turn a two-host podcast script into one MP3 with ElevenLabs text-to-dialogue.

Script format: one line per turn, "SAM: ..." or "MAYA: ...". Lines starting with
# are titles/notes and are skipped. "[PAUSE]" on its own line inserts a few
seconds of silence (after quiz questions, so there's time to think while driving).

Key: ELEVENLABS_API_KEY from the environment, or the Windows user-level variable
of the same name (set it with setx; the key never goes in this repo).

Usage:
  python build_episode.py --voices                      list voices on the account
  python build_episode.py scripts/ep01.txt out.mp3      dry run: character count only
  python build_episode.py scripts/ep01.txt out.mp3 --go actually generate (spends credits)
"""
import os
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
VOICE_NAMES = {"SAM": "Chris", "MAYA": "Jessica"}
CHUNK_CHARS = 2500  # per text-to-dialogue request, split on turn boundaries
PAUSE_SECONDS = 4
FALLBACK_ENV = Path(r"C:\Users\alexa\code\Landlord-Relay\.env")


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
        # Alex OK'd using the HomeRelay account's key for this (2026-10-21).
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
        if speaker not in VOICE_NAMES or not text.strip():
            raise ValueError(f"Bad line in {path}: {raw[:80]}")
        turns.append((speaker, text.strip()))
    return turns


def segments(turns):
    """Group turns into requests: break at pauses and at CHUNK_CHARS."""
    segs, cur, size = [], [], 0
    for speaker, text in turns:
        if speaker == "PAUSE":
            if cur:
                segs.append(cur)
            segs.append("PAUSE")
            cur, size = [], 0
            continue
        if cur and size + len(text) > CHUNK_CHARS:
            segs.append(cur)
            cur, size = [], 0
        cur.append((speaker, text))
        size += len(text)
    if cur:
        segs.append(cur)
    return segs


def dialogue(key, ids, seg):
    body = {
        "model_id": MODEL,
        "inputs": [{"text": t, "voice_id": ids[s]} for s, t in seg],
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


def main():
    if sys.argv[1:] == ["--voices"]:
        for name, vid in sorted(voices(api_key()).items()):
            print(f"{name:20} {vid}")
        return
    src, dst = sys.argv[1], sys.argv[2]
    go = "--go" in sys.argv
    turns = parse(src)
    chars = sum(len(t) for _, t in turns)
    segs = segments(turns)
    print(f"{src}: {len(turns)} turns, {chars:,} characters, {len(segs)} segments")
    if not go:
        print("Dry run. Add --go to generate.")
        return

    key = api_key()
    lib = voices(key)
    missing = [n for n in VOICE_NAMES.values() if n not in lib]
    if missing:
        sys.exit(f"Voices not on account: {missing}. Run --voices and edit VOICE_NAMES.")
    ids = {spk: lib[name] for spk, name in VOICE_NAMES.items()}

    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        silence = tmp / "silence.mp3"
        subprocess.run(
            [ffmpeg, "-y", "-loglevel", "error", "-f", "lavfi",
             "-i", "anullsrc=r=44100:cl=mono", "-t", str(PAUSE_SECONDS),
             "-b:a", "128k", str(silence)],
            check=True,
        )
        parts = []
        for i, seg in enumerate(segs):
            if seg == "PAUSE":
                parts.append(silence)
                continue
            p = tmp / f"part{i:03d}.mp3"
            p.write_bytes(dialogue(key, ids, seg))
            parts.append(p)
            print(f"  segment {i + 1}/{len(segs)} done")
        listing = tmp / "list.txt"
        listing.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
        Path(dst).parent.mkdir(parents=True, exist_ok=True)
        # Re-encode so every part shares one stream format, and even out loudness for the car.
        subprocess.run(
            [ffmpeg, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
             "-i", str(listing), "-af", "loudnorm=I=-16:TP=-1.5",
             "-ar", "44100", "-b:a", "128k", str(dst)],
            check=True,
        )
    print(f"Wrote {dst} ({Path(dst).stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
