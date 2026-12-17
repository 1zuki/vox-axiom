import unittest

from voxaxiom.reader import build_transcript, extract_glossary, split_document


class ReaderTests(unittest.TestCase):
    SAMPLE = """The fluid density rho is measured in kilograms per cubic metre.
The characteristic velocity U is ten metres per second.
Re = rho U L / mu
This is a short methods sentence."""

    def test_extracts_explicit_definitions_only(self):
        glossary = extract_glossary(self.SAMPLE)
        self.assertEqual(glossary["rho"], "measured in kilograms per cubic metre")
        self.assertEqual(glossary["U"], "ten metres per second")
        self.assertNotIn("m", glossary)

    def test_splits_prose_and_equations(self):
        parts = split_document(self.SAMPLE)
        self.assertEqual(parts[2][0], "equation")
        self.assertEqual(parts[3][0], "prose")

    def test_flags_equation_without_explicit_context(self):
        transcript = build_transcript("F = ma\nNo definition is provided.")
        self.assertEqual(transcript[0].status, "review_required")

    def test_marks_equation_with_context_available(self):
        transcript = build_transcript(self.SAMPLE)
        self.assertEqual(transcript[2].status, "context_available")
        self.assertTrue(any(note.startswith("rho =") for note in transcript[2].notes))
        self.assertIn("In this document", transcript[2].spoken)


if __name__ == "__main__":
    unittest.main()
