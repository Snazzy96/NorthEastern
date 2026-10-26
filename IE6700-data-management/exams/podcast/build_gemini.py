"""Gemini TTS backend for the two-host podcast (same script format as build_episode.py).

Why: ElevenLabs v3 dialogue rushed the sentence breaks and 7 hours of v2 scripts
cost more credits than the account has. Gemini takes a plain-English style
prompt ("speak slowly") and inline pause tags, and does both hosts in one call.

Key: GEMINI_API_KEY from the environment or the Windows user variable.

Usage (sample mode, for picking voices):
  python build_gemini.py scripts-v2/part02-inside-the-dbms.txt out.mp3 --lines 22-37 --sam Puck --maya Kore
Options: --pauses (add <short pause> after each sentence)  --model gemini-3.8-flash-tts
"""
import argparse
import base64
import os
import re
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg
import requests

API = "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL = "gemini-3.8-flash-tts"
# Per-turn delivery. The text itself must stay a verbatim transcript (no stage directions).
STYLE = {"SAM": "relaxed and curious, a friend learning this for the first time, speaking slowly",
         "MAYA": "warm and patient, a teacher explaining to a beginner, speaking slowly and clearly"}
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
        m = re.match(r"^(SAM|MAYA):\s*(.+)$", line)
        if m:
            turns.append((m.group(1), m.group(2)))
    return turns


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
    r = requests.post(API, json=body, headers={"x-goog-api-key": key}, timeout=900)
    if r.status_code != 200:
        sys.exit(f"Gemini error {r.status_code}: {r.text[:500]}")
    data = find_audio(r.json())
    if not data:
        sys.exit(f"no audio in response: {r.text[:500]}")
    return base64.b64decode(data)


def to_mp3(wav, dst):
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", "pipe:0", "-b:a", "96k", str(dst)],
                   input=wav, check=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("script")
    p.add_argument("out")
    p.add_argument("--lines")
    p.add_argument("--sam", default="Puck")
    p.add_argument("--maya", default="Kore")
    p.add_argument("--pauses", action="store_true")
    p.add_argument("--model", default=MODEL)
    a = p.parse_args()
    items = contents(parse(a.script, a.lines), a.pauses)
    wav = synth(api_key(), items, a.sam, a.maya, a.model)
    to_mp3(wav, a.out)
    print(f"{a.out}: {(len(wav) - 44) / 48000:.0f} s, {sum(len(i['text']) for i in items)} chars")


if __name__ == "__main__":
    main()
