"""Generate the ten live audio files used by the formula listening pilot."""

from __future__ import annotations

import asyncio
import json
import time
from pathlib import Path

from voxaxiom.normalize import normalize_expression, supported_expressions
from voxaxiom.tts import DEFAULT_VOICE_ID, synthesize_wav


async def generate() -> None:
    output_root = Path("artifacts/audio/formula-pilot-2026-12-11")
    output_root.mkdir(parents=True, exist_ok=True)
    cases = []
    for index, expression in enumerate(supported_expressions(), 1):
        spoken = normalize_expression(expression)
        output = output_root / f"{index:02d}.wav"
        started = time.perf_counter()
        record = {
            "id": f"formula_{index:02d}",
            "expression": expression,
            "spoken": spoken,
            "output": str(output),
        }
        try:
            await synthesize_wav(spoken, output, DEFAULT_VOICE_ID)
            record.update(
                {
                    "status": "ok",
                    "bytes": output.stat().st_size,
                    "latency_s": round(time.perf_counter() - started, 3),
                }
            )
        except Exception as exc:
            record.update(
                {
                    "status": "failed",
                    "error_type": type(exc).__name__,
                    "error": str(exc),
                    "latency_s": round(time.perf_counter() - started, 3),
                }
            )
        cases.append(record)
        print(json.dumps(record, ensure_ascii=False))

    manifest = {
        "date": "2026-12-11",
        "mode": "structure_aware_spoken_targets",
        "voice_id": DEFAULT_VOICE_ID,
        "cases": cases,
    }
    manifest_path = Path("artifacts/formula-pilot-2026-12-11.json")
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(f"Wrote {manifest_path}")


if __name__ == "__main__":
    asyncio.run(generate())
