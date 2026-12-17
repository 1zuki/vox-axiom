# Formula listening pilot

This pilot contains ten live Gradium WAV files generated from a conservative, exact-match verbalization subset. Each item shows the source expression, the spoken target sent to Gradium, and the local audio file.

All 10 requests succeeded and all 10 outputs passed RIFF/WAVE validation. Durations range from 2.48 to 9.20 seconds. This is a listening aid, not a formal semantic-accuracy score; record any pronunciation, grouping, sign, unit, or prosody issue you hear.

1. **`1/(x+y)`** — “One divided by the quantity x plus y, end quantity.” — [play audio](../artifacts/audio/formula-pilot-2026-12-11/01.wav)
2. **`x^(a+b)`** — “x raised to the power a plus b, end power.” — [play audio](../artifacts/audio/formula-pilot-2026-12-11/02.wav)
3. **`-3.2 × 10^-6`** — “Negative three point two times ten raised to negative six.” — [play audio](../artifacts/audio/formula-pilot-2026-12-11/03.wav)
4. **`9.81 m/s²`** — “Nine point eight one metres per second squared.” — [play audio](../artifacts/audio/formula-pilot-2026-12-11/04.wav)
5. **`5.0 ± 0.2 mm`** — “Five point zero plus or minus zero point two millimetres.” — [play audio](../artifacts/audio/formula-pilot-2026-12-11/05.wav)
6. **`∂h/∂t + ∂(hu)/∂x = 0`** — “Partial derivative of h with respect to t, plus partial derivative of the product h times u with respect to x, equals zero.” — [play audio](../artifacts/audio/formula-pilot-2026-12-11/06.wav)
7. **`∫_0^T f(t) dt`** — “Integral from zero to capital T of f of t, with respect to t.” — [play audio](../artifacts/audio/formula-pilot-2026-12-11/07.wav)
8. **`∇ · u = 0`** — “Divergence of u equals zero.” — [play audio](../artifacts/audio/formula-pilot-2026-12-11/08.wav)
9. **`Re = ρUL/μ`** — the literal precision target is “R e equals the product rho times capital U times capital L, divided by mu.” The opt-in fluid-mechanics target is “Reynolds number, R e, equals rho, the fluid density, times U, the characteristic velocity, times L, the characteristic length, divided by mu, the dynamic viscosity.” — [literal audio](../artifacts/audio/formula-pilot-2026-12-11/09.wav) — contextual audio will be added in the next context pilot.
10. **`p < 10^-3`** — “p is less than ten raised to negative three.” — [play audio](../artifacts/audio/formula-pilot-2026-12-11/10.wav)

The machine-readable record is [formula-pilot-2026-12-11.json](../artifacts/formula-pilot-2026-12-11.json). Recreate the files with `PYTHONPATH=src .venv/bin/python scripts/generate_formula_pilot.py` after ensuring the output directory is empty or using a new date/ directory name.
