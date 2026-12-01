# Task-1: Extractor (test cases for extractor.py)
# The author, Kumi Weilbacher, would like to acknowledge the use of ChatGPT which was created by OpenAI to provide guidance on additional test cases that
# may play a key role in this process. Additional sources are provided below in correspondence to a particular code block.

# Python Library References: https://docs.python.org/3/library/unittest.html
#                            https://docs.python.org/3/library/unittest.mock.html
#                            https://docs.python.org/3/library/tempfile.html
import unittest
import os
import tempfile
from unittest.mock import patch
from src.extractor import process_two_files
from src.extractor import save_llm_log

# Functions from extractor.py
from src.extractor import (
    valid_pdfs,
    zero_shot_prompt,
    few_shot_prompt,
    chain_of_thought
)

# Test cases for the six functions. One test case for each of the six functions
# Reference for syntax and structure: https://medium.com/@sachinsoni600517/unit-testing-in-python-a-comprehensive-guide-for-beginners-985eec71bb4d
class TestExtractor(unittest.TestCase):
    # References FUNCTION 1 from extractor.py
    def test_valid_pdfs(self):
        # Temp PDFs for testing purposes
        with tempfile.NamedTemporaryFile(suffix=".pdf") as pdf1:
            with tempfile.NamedTemporaryFile(suffix=".pdf") as pdf2:
                result = valid_pdfs(pdf1.name, pdf2.name)
                self.assertTrue(result)
    def test_missing_pdf(self):
        with self.assertRaises(FileNotFoundError):
            valid_pdfs("missing1.pdf", "missing2.pdf")
            
    # References FUNCTION 2 from extractor.py
    def test_zero_shot_prompt(self):
        prompt = zero_shot_prompt()
        self.assertIsInstance(prompt, str)
        self.assertIn("key data elements", prompt.lower())
        
    # References FUNCTION 3 from extractor.py
    def test_few_shot_prompt(self):
        prompt = few_shot_prompt()
        self.assertIsInstance(prompt, str)
        self.assertIn("example", prompt.lower())
        
    # References FUNCTION 4 from extractor.py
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
        
    # References FUNCTION 6 from extractor.py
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
