import io
import json
import unittest
from unittest.mock import MagicMock, patch
from urllib.error import URLError
from marketing_agents.providers import ProviderError, generate


class ProviderTests(unittest.TestCase):
    @patch.dict("os.environ", {"ANTHROPIC_API_KEY": "test", "OPENAI_API_KEY": "test", "GEMINI_API_KEY": "test"})
    @patch("marketing_ai.providers.safe_open")
    def test_adapters(self, request):
        cases = {
            "claude": {"content": [{"type": "text", "text": "ok"}]},
            "openai": {"choices": [{"message": {"content": "ok"}}]},
            "gemini": {"candidates": [{"content": {"parts": [{"text": "ok"}]}}]},
            "ollama": {"response": "ok"},
        }
        for provider, payload in cases.items():
            with self.subTest(provider=provider):
                request.return_value = io.BytesIO(json.dumps(payload).encode())
                self.assertEqual(generate(provider, "test-model", "hello"), "ok")
                self.assertEqual(json.loads(request.call_args.args[0].data)["model"], "test-model") if provider != "gemini" else self.assertIn("test-model", request.call_args.args[0].full_url)

    @patch.dict("os.environ", {}, clear=True)
    def test_missing_key(self):
        with self.assertRaisesRegex(ValueError, "OPENAI_API_KEY"):
            generate("openai", "model", "hello")

    def test_unknown_provider(self):
        with self.assertRaises(ValueError):
            generate("unknown", "model", "hello")

    @patch("marketing_ai.providers.safe_open")
    def test_empty_response(self, request):
        request.return_value = io.BytesIO(b'{"response": ""}')
        with self.assertRaises(RuntimeError):
            generate("ollama", "model", "hello")

    @patch.dict("os.environ", {
        "ANTHROPIC_API_KEY": "test-only", "OPENAI_API_KEY": "test-only",
        "GEMINI_API_KEY": "test-only", "OLLAMA_HOST": "https://ollama.example.invalid",
    }, clear=True)
    @patch("marketing_ai.providers.safe_open")
    def test_malformed_json(self, request):
        for provider in ("claude", "openai", "gemini", "ollama"):
            with self.subTest(provider=provider):
                request.reset_mock()
                with io.BytesIO(b'{"private-detail": invalid}') as response:
                    request.return_value = response
                    with self.assertRaisesRegex(
                        ProviderError, "^Provider request failed or returned an invalid response$"
                    ):
                        generate(provider, "test-model", "hello", timeout=2)
                self.assertEqual(request.call_count, 1)
                self.assertEqual(request.call_args.args[1], 2)

    @patch.dict("os.environ", {
        "ANTHROPIC_API_KEY": "test-only", "OPENAI_API_KEY": "test-only",
        "GEMINI_API_KEY": "test-only", "OLLAMA_HOST": "https://ollama.example.invalid",
    }, clear=True)
    @patch("marketing_ai.providers.safe_open")
    def test_timeouts(self, request):
        for provider in ("claude", "openai", "gemini", "ollama"):
            for phase in ("connect", "wrapped-connect", "read"):
                with self.subTest(provider=provider, phase=phase):
                    request.reset_mock(side_effect=True, return_value=True)
                    timeout = TimeoutError("synthetic private transport detail")
                    if phase == "connect":
                        request.side_effect = timeout
                    elif phase == "wrapped-connect":
                        request.side_effect = URLError(timeout)
                    else:
                        response = MagicMock()
                        request.return_value.__enter__.return_value = response
                        response.read.side_effect = timeout
                    with self.assertRaisesRegex(
                        ProviderError, "^Provider request failed or returned an invalid response$"
                    ):
                        generate(provider, "test-model", "hello", timeout=2)
                    self.assertEqual(request.call_count, 1)
                    self.assertEqual(request.call_args.args[1], 2)
                    if phase == "read":
                        response.read.assert_called_once()
