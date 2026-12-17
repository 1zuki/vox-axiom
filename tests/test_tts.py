import asyncio
import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import ModuleType, SimpleNamespace
from unittest.mock import AsyncMock, Mock, patch

from voxaxiom.tts import DEFAULT_VOICE_ID, synthesize_wav


class SynthesizeWavTests(unittest.TestCase):
    def test_requires_api_key_without_creating_output(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "audio.wav"
            with patch.dict(os.environ, {}, clear=True):
                with self.assertRaisesRegex(RuntimeError, "GRADIUM_API_KEY"):
                    asyncio.run(synthesize_wav("hello", output))
            self.assertFalse(output.exists())

    def test_calls_gradium_and_writes_audio(self):
        client = SimpleNamespace(
            tts=AsyncMock(return_value=SimpleNamespace(raw_data=b"wav-data"))
        )
        gradium = ModuleType("gradium")
        gradium.client = SimpleNamespace(GradiumClient=Mock(return_value=client))

        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "nested" / "audio.wav"
            with patch.dict(os.environ, {"GRADIUM_API_KEY": "test-only"}):
                with patch.dict(sys.modules, {"gradium": gradium}):
                    asyncio.run(synthesize_wav("Keep the sign: -0.5.", output))

            client.tts.assert_awaited_once_with(
                setup={"voice_id": DEFAULT_VOICE_ID, "output_format": "wav"},
                text="Keep the sign: -0.5.",
            )
            self.assertEqual(output.read_bytes(), b"wav-data")

    def test_does_not_overwrite_existing_audio(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "audio.wav"
            output.write_bytes(b"existing")
            with patch.dict(os.environ, {"GRADIUM_API_KEY": "test-only"}):
                with self.assertRaises(FileExistsError):
                    asyncio.run(synthesize_wav("hello", output))
            self.assertEqual(output.read_bytes(), b"existing")


if __name__ == "__main__":
    unittest.main()
