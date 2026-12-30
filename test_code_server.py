import json
from io import BytesIO
import unittest
from unittest.mock import patch

import code_server


class CodeServerTests(unittest.TestCase):
    def test_accepts_supported_language_and_trims_prompt(self):
        prompt, language = code_server.parse_generation_request(
            b'{"prompt":"  Summiere Zahlen  ","language":"python"}'
        )
        self.assertEqual(prompt, "Summiere Zahlen")
        self.assertEqual(language, "python")

    def test_rejects_unsupported_language(self):
        with self.assertRaisesRegex(code_server.RequestError, "Unterstützte Sprachen"):
            code_server.parse_generation_request(
                b'{"prompt":"Mach etwas","language":"ruby"}'
            )

    def test_rejects_prompt_over_limit(self):
        request = json.dumps({
            "prompt": "x" * (code_server.MAX_PROMPT_CHARS + 1),
            "language": "python",
        }).encode()
        with self.assertRaisesRegex(code_server.RequestError, "8000 Zeichen"):
            code_server.parse_generation_request(request)

    def test_extracts_chat_completion_code(self):
        result = code_server.extract_code({
            "choices": [{"message": {"content": "print('Hallo')"}}]
        })
        self.assertEqual(result, "print('Hallo')")

    @patch.dict("os.environ", {
        "CODE_API_URL": "https://api.example.test/v1/chat/completions",
        "CODE_API_KEY": "test-key",
        "CODE_API_MODEL": "test-model",
    }, clear=True)
    @patch("code_server.urlopen")
    def test_sends_generation_request_to_configured_api(self, mock_urlopen):
        mock_urlopen.return_value = BytesIO(json.dumps({
            "choices": [{"message": {"content": "console.log('Hallo')"}}]
        }).encode())
        code = code_server.generate_code("Gib Hallo aus", "javascript")

        request = mock_urlopen.call_args.args[0]
        self.assertEqual(code, "console.log('Hallo')")
        self.assertEqual(request.full_url, "https://api.example.test/v1/chat/completions")
        self.assertEqual(request.get_header("Authorization"), "Bearer test-key")
        self.assertIn("test-model", request.data.decode())

    def test_api_url_requires_https_except_localhost(self):
        self.assertTrue(code_server.api_url_is_valid("https://api.example.test/v1/chat/completions"))
        self.assertTrue(code_server.api_url_is_valid("http://localhost:9000/v1/chat/completions"))
        self.assertFalse(code_server.api_url_is_valid("http://api.example.test/v1/chat/completions"))
        self.assertFalse(code_server.api_url_is_valid("file:///tmp/api"))

    def test_rejects_cross_origin_requests(self):
        self.assertTrue(code_server.origin_matches_host("http://127.0.0.1:8000", "127.0.0.1:8000"))
        self.assertTrue(code_server.origin_matches_host(None, "127.0.0.1:8000"))
        self.assertFalse(code_server.origin_matches_host("https://attacker.example", "127.0.0.1:8000"))

    @patch.dict("os.environ", {}, clear=True)
    def test_requires_server_side_api_configuration(self):
        with self.assertRaisesRegex(RuntimeError, "CODE_API_URL"):
            code_server.generate_code("Summiere Zahlen", "python")


if __name__ == "__main__":
    unittest.main()
