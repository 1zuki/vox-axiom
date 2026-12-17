"""Generate live audio for the bounded cross-domain glossary pilot."""

from __future__ import annotations

import asyncio
import json
import time
from pathlib import Path

from voxaxiom.normalize import normalize_expression
from voxaxiom.tts import DEFAULT_VOICE_ID, synthesize_wav


CASES = (
    ("fluid_mechanics", "Re = ρUL/μ"),
    ("classical_mechanics", "F = ma"),
    ("classical_mechanics", "p = mv"),
    ("linear_algebra", "v = v₁ i + v₂ j + v₃ k"),
    ("pure_math", "a · b = |a||b| cos θ"),
    ("chemistry", "c = n/V"),
    ("chemistry", "n = m/M"),
    ("chemistry", "A = εlc"),
    ("biology", "dN/dt = rN"),
    ("biology", "v = Vmax [S]/(Km + [S])"),
)


async def generate() -> None:
    output_root = Path("artifacts/audio/context-pilot-2026-12-11")
    output_root.mkdir(parents=True, exist_ok=True)
    cases = []
    for index, (context, expression) in enumerate(CASES, 1):
        spoken = normalize_expression(expression, context=context)
        output = output_root / f"{index:02d}-{context}.wav"
        started = time.perf_counter()
        record = {
            "id": f"context_{index:02d}",
            "context": context,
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
        "mode": "context_glossary_spoken_targets",
        "voice_id": DEFAULT_VOICE_ID,
        "cases": cases,
    }
    manifest_path = Path("artifacts/context-pilot-2026-12-11.json")
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(f"Wrote {manifest_path}")


if __name__ == "__main__":
    asyncio.run(generate())
