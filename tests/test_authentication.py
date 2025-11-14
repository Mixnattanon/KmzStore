import os
import unittest
from unittest.mock import patch

from gemini.authentication import configure_gemini


class TestAuthentication(unittest.TestCase):
    @patch("gemini.authentication.genai")
    @patch.dict(os.environ, {}, clear=True)
    def test_configure_with_api_key_argument(self, mock_genai):
        """
        Tests that the client is configured with the provided API key.
        """
        api_key = "test_api_key"
        configure_gemini(api_key=api_key)
        mock_genai.configure.assert_called_once_with(api_key=api_key)

    @patch("gemini.authentication.genai")
    @patch.dict(os.environ, {"GOOGLE_API_KEY": "test_env_api_key"})
    def test_configure_with_environment_variable(self, mock_genai):
        """
        Tests that the client is configured with the environment variable API key.
        """
        configure_gemini()
        mock_genai.configure.assert_called_once_with(api_key="test_env_api_key")

    @patch("gemini.authentication.genai")
    @patch.dict(os.environ, {}, clear=True)
    def test_configure_no_api_key(self, mock_genai):
        """
        Tests that a ValueError is raised when no API key is provided.
        """
        with self.assertRaises(ValueError):
            configure_gemini()
        mock_genai.configure.assert_not_called()

    @patch("gemini.authentication.genai")
    @patch.dict(os.environ, {"GOOGLE_API_KEY": "test_env_api_key"})
    def test_configure_with_argument_and_env_variable(self, mock_genai):
        """
        Tests that the provided API key takes precedence over the environment variable.
        """
        api_key = "test_api_key"
        configure_gemini(api_key=api_key)
        mock_genai.configure.assert_called_once_with(api_key=api_key)


if __name__ == "__main__":
    unittest.main()