import os
from pathlib import Path

DEFAULT_VOICE_ID = "YTpq7expH9539ERJ"


async def synthesize_wav(
    text: str, output_path: Path, voice_id: str = DEFAULT_VOICE_ID
) -> None:
    if not text.strip():
        raise ValueError("Text must not be empty.")
    if not os.environ.get("GRADIUM_API_KEY"):
        raise RuntimeError("Set GRADIUM_API_KEY in the environment before synthesis.")
    if output_path.exists():
        raise FileExistsError(f"Output already exists: {output_path}")

    import gradium

    client = gradium.client.GradiumClient()
    result = await client.tts(
        setup={"voice_id": voice_id, "output_format": "wav"}, text=text
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(result.raw_data)
