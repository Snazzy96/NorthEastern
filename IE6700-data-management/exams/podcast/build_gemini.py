"""Gemini TTS backend for the two-host podcast (same script format as build_episode.py).

Why: ElevenLabs v3 dialogue rushed the sentence breaks and 7 hours of v2 scripts
cost more credits than the account has. Gemini takes a per-turn style ("speaking
slowly") and inline pause tags, and does both hosts in one call.

Long scripts are rendered in ~2 minute chunks (cached in cache/ so a failed run
only redoes what's missing), with real silence between chunks and at [PAUSE].

Key: GEMINI_API_KEY from the environment or the Windows user variable.

Usage:
  python build_gemini.py scripts-v2/part02-inside-the-dbms.txt out.mp3                full part
  python build_gemini.py scripts-v2/part02-inside-the-dbms.txt out.mp3 --lines 22-37  sample clip
Options: --sam Puck --maya Kore (Alex picked sample A, 2026-10-26)  --no-pauses  --model gemini-3.8-flash-tts
"""
import argparse
import base64
import hashlib
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import imageio_ffmpeg
import requests

API = "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL = "gemini-3.8-flash-tts"
# Per-turn delivery. The text itself must stay a verbatim transcript (no stage directions).
STYLE = {"SAM": "relaxed and curious, a friend learning this for the first time, speaking slowly",
         "MAYA": "warm and patient, a teacher explaining to a beginner, speaking slowly and clearly"}
CHUNK_CHARS = 1800  # the 1,600-character samples came out clean
GAP_MS = 500
PAUSE_SECONDS = 4
SAMPLE_RATE = 24000
CACHE = Path(__file__).parent / "cache"
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()


def api_key():
    key = os.environ.get("GEMINI_API_KEY")
    if not key and os.name == "nt":
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
                key = winreg.QueryValueEx(k, "GEMINI_API_KEY")[0]
        except OSError:
            pass
    if not key:
        sys.exit("GEMINI_API_KEY not set (run: setx GEMINI_API_KEY <key>)")
    return key


def parse(path, lines=None):
    raw = Path(path).read_text(encoding="utf-8").splitlines()
    if lines:
        a, b = (int(x) for x in lines.split("-"))
        raw = raw[a - 1:b]
    turns = []
    for line in (r.strip() for r in raw):
        if not line or line.startswith("#"):
            continue
        if line == "[PAUSE]":
            turns.append(("PAUSE", ""))
            continue
        m = re.match(r"^(SAM|MAYA):\s*(.+)$", line)
        if not m:
            raise ValueError(f"Bad line in {path}: {line[:80]}")
        turns.append((m.group(1), m.group(2)))
    return turns


def chunks(turns):
    out, cur, size = [], [], 0
    for speaker, text in turns:
        if speaker == "PAUSE":
            if cur:
                out.append(cur)
            out.append("PAUSE")
            cur, size = [], 0
            continue
        if cur and size + len(text) > CHUNK_CHARS:
            out.append(cur)
            cur, size = [], 0
        cur.append((speaker, text))
        size += len(text)
    if cur:
        out.append(cur)
    return out


def contents(turns, pauses):
    out = []
    for speaker, text in turns:
        if pauses:
            text = re.sub(r"([.?!])\s+(?=\S)", r"\1 <short pause> ", text)
        out.append({"type": "text", "text": text, "annotations": [
            {"type": "speech_metadata", "speaker": speaker, "style": STYLE[speaker]}]})
    return out


def find_audio(node):
    if isinstance(node, dict):
        if isinstance(node.get("data"), str) and len(node["data"]) > 1000:
            return node["data"]
        node = list(node.values())
    if isinstance(node, list):
        for v in node:
            hit = find_audio(v)
            if hit:
                return hit
    return None


def synth(key, items, sam, maya, model):
    body = {
        "model": model,
        "input": [{"type": "user_input", "content": items}],
        "response_format": {"type": "audio"},
        "generation_config": {"speech_config": {"speakers": [
            {"speaker": "SAM", "voice": sam}, {"speaker": "MAYA", "voice": maya}]}},
    }
    for attempt in range(6):
        try:
            r = requests.post(API, json=body, headers={"x-goog-api-key": key}, timeout=900)
        except requests.RequestException as e:
            r, err = None, str(e)
        if r is not None and r.status_code == 200:
            data = find_audio(r.json())
            if data:
                return base64.b64decode(data)
            err = f"no audio in response: {r.text[:300]}"
        elif r is not None:
            err = f"Gemini error {r.status_code}: {r.text[:300]}"
            if r.status_code not in (429, 500, 502, 503, 504):
                sys.exit(err)
        time.sleep(20 * (attempt + 1))
    sys.exit(err)


def ff(*args, **kw):
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", *args], check=True, **kw)


def silence(path, ms):
    ff("-f", "lavfi", "-i", f"anullsrc=r={SAMPLE_RATE}:cl=mono", "-t", f"{ms / 1000:.3f}", str(path))


def render(turns, dst, sam, maya, model, pauses):
    key = api_key()
    plan = chunks(turns)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        files = []
        for i, c in enumerate(plan):
            if c == "PAUSE":
                p = tmp / f"p{i:03d}.wav"
                silence(p, PAUSE_SECONDS * 1000)
                files.append(p)
                continue
            items = contents(c, pauses)
            sig = repr((model, sam, maya, STYLE, items))
            raw = CACHE / f"g-{hashlib.sha1(sig.encode()).hexdigest()}.wav"
            if not raw.exists():
                CACHE.mkdir(exist_ok=True)
                raw.with_suffix(".part").write_bytes(synth(key, items, sam, maya, model))
                raw.with_suffix(".part").replace(raw)
            wav = tmp / f"c{i:03d}.wav"
            ff("-i", str(raw), "-ar", str(SAMPLE_RATE), "-ac", "1", str(wav))
            gap = tmp / f"g{i:03d}.wav"
            silence(gap, GAP_MS)
            files += [wav, gap]
            print(f"  {Path(dst).stem}: chunk {i + 1}/{len(plan)}", flush=True)
        listing = tmp / "list.txt"
        listing.write_text("".join(f"file '{p.as_posix()}'\n" for p in files))
        Path(dst).parent.mkdir(parents=True, exist_ok=True)
        ff("-f", "concat", "-safe", "0", "-i", str(listing), "-af", "loudnorm=I=-16:TP=-1.5",
           "-ar", str(SAMPLE_RATE), "-b:a", "64k", str(dst))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("script")
    p.add_argument("out")
    p.add_argument("--lines")
    p.add_argument("--sam", default="Puck")
    p.add_argument("--maya", default="Kore")
    p.add_argument("--no-pauses", action="store_true")
    p.add_argument("--model", default=MODEL)
    a = p.parse_args()
    turns = parse(a.script, a.lines)
    render(turns, a.out, a.sam, a.maya, a.model, not a.no_pauses)
    print(f"{a.out}: done, {sum(len(t) for _, t in turns)} chars")


if __name__ == "__main__":
    main()
