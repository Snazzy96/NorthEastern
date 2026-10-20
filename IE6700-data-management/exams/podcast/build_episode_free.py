"""Free fallback: same script format as build_episode.py, voiced with edge-tts
(Microsoft neural voices, no account). Audio tags like [laughs] are stripped
since these voices would read them out loud.

Usage: python build_episode_free.py scripts/ep01.txt out.mp3
"""
import asyncio
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import edge_tts
import imageio_ffmpeg

from build_episode import PAUSE_SECONDS, parse

VOICES = {"SAM": "en-US-AndrewMultilingualNeural", "MAYA": "en-US-AvaMultilingualNeural"}
RATE = "+5%"
TAG = re.compile(r"\[[a-z ]+\]\s*", re.I)


async def synth(sem, voice, text, out):
    async with sem:
        for attempt in range(4):
            try:
                await edge_tts.Communicate(text, voice, rate=RATE).save(str(out))
                if out.stat().st_size:
                    return
            except Exception:
                if attempt == 3:
                    raise
            await asyncio.sleep(2 * (attempt + 1))


async def main(src, dst):
    turns = parse(src)
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        silence = tmp / "silence.mp3"
        subprocess.run(
            [ffmpeg, "-y", "-loglevel", "error", "-f", "lavfi",
             "-i", "anullsrc=r=24000:cl=mono", "-t", str(PAUSE_SECONDS),
             "-b:a", "48k", str(silence)],
            check=True,
        )
        sem = asyncio.Semaphore(6)
        parts, jobs = [], []
        for i, (speaker, text) in enumerate(turns):
            if speaker == "PAUSE":
                parts.append(silence)
                continue
            out = tmp / f"t{i:04d}.mp3"
            parts.append(out)
            jobs.append(synth(sem, VOICES[speaker], TAG.sub("", text), out))
        await asyncio.gather(*jobs)
        listing = tmp / "list.txt"
        listing.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
        Path(dst).parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            [ffmpeg, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
             "-i", str(listing), "-af", "loudnorm=I=-16:TP=-1.5",
             "-ar", "24000", "-b:a", "64k", str(dst)],
            check=True,
        )
    print(f"Wrote {dst} ({Path(dst).stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2]))
