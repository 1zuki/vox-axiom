# TensorTonic notebook submission checklist

Checked against the live [Gradium × TensorTonic Voice Challenge page](https://www.tensortonic.com/contests/gradium-voice-challenge) on 18 December 2026.

## Local validation

Completed locally on 18 December 2026:

- The notebook executed from top to bottom in the project `.venv`.
- A live Gradium synthesis request succeeded and produced a mono, 48 kHz PCM WAV file.
- The local request ID was `voj6D9Kt5Us`.
- The repository test suite passed: 14 tests passed.

This confirms local notebook behavior. It does not confirm the hosted TensorTonic notebook, the required feedback form, or final contest submission.

The contest requires the judged product to be built inside the TensorTonic notebook. Speech produced by the project must come from live Gradium calls. The notebook may use uploaded audio as input, but it has no live microphone. Audio files may need to be regenerated after a session reload, so the notebook keeps the synthesis cell runnable.

VoxAxiom's submission path is:

1. Run the install cell in the hosted notebook.
2. Upload a selectable-text PDF, TXT, or Markdown file, or use the built-in demo.
3. Inspect the extracted transcript and explicit glossary.
4. Select a small set of segments to speak.
5. Generate live Gradium audio and record the printed request/session ID.
6. Record at least one concrete finding with input, session ID, expectation, observation, and category.
7. Complete the required Feedback for Gradium form.
8. Save the notebook with **Save & Run All**, then submit that saved version from the contest page before **20 December 2026, 9:00 PM IST**.

The contest page lists five evaluation dimensions: usefulness and originality (30%), use of Gradium (30%), findings (20%), build quality (15%), and demo video (5%). The notebook therefore keeps the transcript visible before audio, demonstrates live Gradium output, and provides a findings template.

The product claim is intentionally bounded: PDF is the input; the inspectable, context-aware transcript is the product. The current extractor does not promise correct reconstruction of scanned equations, multi-column layout, tables, or figures. It flags equations without explicit definitions instead of silently guessing symbol meanings.
