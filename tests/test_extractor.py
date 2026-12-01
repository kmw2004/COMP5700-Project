import unittest
import os
import tempfile
from unittest.mock import patch
from src.extractor import process_two_files
from src.extractor import save_llm_log

from src.extractor import (
    valid_pdfs,
    zero_shot_prompt,
    few_shot_prompt,
    chain_of_thought
)


class TestExtractor(unittest.TestCase):
    def test_valid_pdfs(self):
        # Create two temporary PDF files for testing
        with tempfile.NamedTemporaryFile(suffix=".pdf") as pdf1:
            with tempfile.NamedTemporaryFile(suffix=".pdf") as pdf2:
                result = valid_pdfs(pdf1.name, pdf2.name)
                self.assertTrue(result)

    def test_missing_pdf(self):
        with self.assertRaises(FileNotFoundError):
            valid_pdfs("missing1.pdf", "missing2.pdf")

    def test_zero_shot_prompt(self):
        prompt = zero_shot_prompt()
        self.assertIsInstance(prompt, str)
        self.assertIn("key data elements", prompt.lower())

    def test_few_shot_prompt(self):
        prompt = few_shot_prompt()
        self.assertIsInstance(prompt, str)
        self.assertIn("example", prompt.lower())

    def test_chain_of_thought(self):
        prompt = chain_of_thought()
        self.assertIsInstance(prompt, str)
        self.assertIn("steps", prompt.lower())

    @patch("src.extractor.process_file")
    def test_process_two_files(self, mock_process):
        mock_process.side_effect = ["result1", "result2"]

        with tempfile.NamedTemporaryFile(suffix=".pdf") as pdf1:
            with tempfile.NamedTemporaryFile(suffix=".pdf") as pdf2:

                result = process_two_files(
                    pdf1.name,
                    pdf2.name,
                    "test prompt",
                    "zero-shot"
                )

        self.assertEqual(result, ("result1", "result2"))
        self.assertEqual(mock_process.call_count, 2)

    def test_save_llm_log(self):
        with tempfile.NamedTemporaryFile(mode="r+", suffix=".txt", delete_on_close=False) as log_file:

            save_llm_log(
                "Gemma 3:1B",
                "Test prompt",
                "zero-shot",
                '{"element1": {"name": "Test KDE"}}',
                log_file.name
            )

            log_file.seek(0)
            content = log_file.read()

            self.assertIn("*LLM Name*", content)
            self.assertIn("*Prompt Used*", content)
            self.assertIn("*Prompt Type*", content)
            self.assertIn("*LLM Output*", content)

if __name__ == "__main__":
    unittest.main()
