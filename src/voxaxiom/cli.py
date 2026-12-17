import argparse
import asyncio
from pathlib import Path

from .tts import DEFAULT_VOICE_ID, synthesize_wav


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Synthesize text with Gradium.")
    parser.add_argument("text", nargs="+", help="Text to synthesize")
    parser.add_argument(
        "--output", type=Path, default=Path("artifacts/audio/speech.wav")
    )
    parser.add_argument("--voice-id", default=DEFAULT_VOICE_ID)
    args = parser.parse_args(argv)

    try:
        asyncio.run(synthesize_wav(" ".join(args.text), args.output, args.voice_id))
    except (FileExistsError, RuntimeError, ValueError) as exc:
        parser.error(str(exc))

    print(f"Saved audio to {args.output}")
    return 0
