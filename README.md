# VoxAxiom

**Every symbol matters. Make science speak accurately.**

VoxAxiom is a Gradium-powered reader for mathematics, science, and engineering text. It aims to make spoken technical content easier to inspect by preserving the source and showing how each supported expression is verbalized.

## Current state

The current build provides a raw text-to-speech command plus a deliberately small, exact-match formula verbalizer. It includes a live ten-expression listening pilot with source text, spoken targets, and generated WAV files. The verbalizer also supports an explicit fluid-mechanics glossary for the Reynolds-number example, so symbols can be spoken with their documented domain meaning instead of only their typography. This pilot demonstrates the workflow; it is not a formal speech-accuracy benchmark.

## Run a synthesis

Install the project and its Gradium client:

```bash
python -m venv .venv
.venv/bin/python -m pip install -e .
```

Make `GRADIUM_API_KEY` available in your shell, then synthesize a short public or original example:

```bash
.venv/bin/python -m voxaxiom --output artifacts/audio/example.wav \
  "The acceleration is 9.81 metres per second squared."
```

The default voice is `YTpq7expH9539ERJ`; choose another Gradium voice with `--voice-id`. The command does not print the API key. Audio files are written under `artifacts/`, which is ignored by Git. Text sent to Gradium is processed by the external service, so do not send confidential material.

## Formula listening pilot

The [formula listening sheet](docs/formula-pilot-2026-12-11.md) links ten live audio examples covering fractions, powers, signs, units, uncertainty, derivatives, integrals, divergence, a Reynolds-number expression, and an inequality. The normalizer intentionally rejects expressions outside this tested subset instead of guessing.

The [cross-domain context listening sheet](docs/context-pilot-2026-12-11.md) adds glossary-backed examples from fluid mechanics, classical mechanics, linear algebra, pure mathematics, chemistry, and biology. Context is explicit and opt-in; the same symbol is never assigned a domain meaning silently.

## Contest notebook

The submission artifact is [voxaxiom-paper-reader.ipynb](output/jupyter-notebook/voxaxiom-paper-reader.ipynb). It accepts PDF, TXT, or Markdown input, extracts explicit symbol definitions, shows an inspectable transcript, flags undefined equations, and generates selected audio with live Gradium calls. See the [contest notebook checklist](docs/contest-notebook-checklist.md) before copying the cells into TensorTonic.

The notebook was executed locally on 18 December 2026. A live Gradium request produced a valid mono, 48 kHz PCM WAV, and all 14 repository tests passed. Local execution does not verify the hosted TensorTonic run, feedback form, saved version, or final submission.

## Development

Run the local tests with the standard library:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

`IDEA.md` and `ROADMAP.md` are local planning files and are ignored by Git. Generated files under `artifacts/` are local too. The `docs/` directory is not ignored, so project documentation placed there can be versioned normally.

## Project direction

The intended first experiment compares raw Gradium speech with a conservative, structure-aware verbalization on a small set of STEM examples. The source blueprint sets the scope and evaluation principles; implementation should remain limited to forms that can be checked. VoxAxiom is an exploratory accessibility-oriented prototype, not a certified system or a replacement for established screen readers.

## References

- [Gradium Python client](https://github.com/gradium-ai/gradium-py)
- [Gradium API documentation](https://docs.gradium.ai/)
- [Gradium × TensorTonic Voice Challenge](https://www.tensortonic.com/contests/gradium-voice-challenge)
