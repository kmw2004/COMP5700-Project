# Task-2: Comparator (test cases for comparator.py)
# AI Disclosure statement: The author, Kumi Weilbacher, would like to acknowledge the use of ChatGPT which was created by OpenAI to provide guidance of test case implementation 
# and ensuring all tests pass. Additional resources are provided below.

# Python Library References: https://docs.python.org/3/library/unittest.html
#                            https://docs.python.org/3/library/unittest.mock.html
#                            https://docs.python.org/3/library/tempfile.html
import unittest
import tempfile
import os
import yaml

from src.comparator import load_yaml_files
from src.comparator import compare_names
from src.comparator import compare_requirements

# Test cases for the three functions. One test case for each of the three functions.
class TestComparator(unittest.TestCase):
    # References FUNCTION 1
    def test_load_yaml_files(self):
        data1 = {"element1": {"name": "Container Security", "requirements": ["Req A"]}}
        data2 = {"element1": {"name": "Container Logging", "requirements": ["Req B"]}}

        with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as file1:
            yaml.dump(data1, file1)
            path1 = file1.name
        with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as file2:
            yaml.dump(data2, file2)
            path2 = file2.name
        try:
            result1, result2 = load_yaml_files(path1, path2)

            self.assertEqual(result1, data1)
            self.assertEqual(result2, data2)
        finally:
            os.remove(path1)
            os.remove(path2)

    # References FUNCTION 2
    def test_compare_names(self):
        data1 = {
            "element1": {"name": "Container Security", "requirements": []},
            "element2": {"name": "Logging", "requirements": []}
        }
        data2 = {
            "element1": {"name": "Container Security", "requirements": []},
            "element2": {"name": "Audit Logging", "requirements": []}
        }

        with tempfile.NamedTemporaryFile(mode="r+", suffix=".txt", delete_on_close=False) as output:
            result = compare_names(data1, data2, output.name)

            output.seek(0)
            content = output.read()

            self.assertEqual(result[0], {"Logging"})
            self.assertEqual(result[1], {"Audit Logging"})
            self.assertIn("Logging", content)
            self.assertIn("Audit Logging", content)
            
    # References FUNCTION 3
    def test_compare_requirements(self):
        data1 = {
            "element1": {
                "name": "Container Security",
                "requirements": ["Restrict privileges", "Use trusted images"]
            }
        }

        data2 = {
            "element1": {
                "name": "Container Security",
                "requirements": ["Restrict privileges", "Use signed images"]
            }
        }

        with tempfile.NamedTemporaryFile(mode="r+", suffix=".txt", delete_on_close=False) as output:
            result = compare_requirements(data1, data2, output.name)

            output.seek(0)
            content = output.read()

            self.assertIn("Container Security", result)
            self.assertEqual(
                result["Container Security"]["only_in_file1"],
                {"Use trusted images"}
            )
            self.assertEqual(
                result["Container Security"]["only_in_file2"],
                {"Use signed images"}
            )

            self.assertIn("Container Security,Use trusted images", content)
            self.assertIn("Container Security,Use signed images", content)
            
    # Additional test case when given 'NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS'
    def test_no_differences(self):
        data1 = {
            "element1": {
                "name": "Container Security",
                "requirements": ["Restrict privileges", "Use trusted images"]
            }
        }

        data2 = {
            "element1": {
                "name": "Container Security",
                "requirements": ["Restrict privileges", "Use trusted images"]
            }
        }

        with tempfile.NamedTemporaryFile(mode="r+", suffix=".txt", delete_on_close=False) as names_output, \
             tempfile.NamedTemporaryFile(mode="r+", suffix=".txt", delete_on_close=False) as requirements_output:

            result_names = compare_names(data1, data2, names_output.name)
            result_requirements = compare_requirements(
                data1, data2, requirements_output.name
            )

            names_output.seek(0)
            requirements_output.seek(0)

            self.assertEqual(result_names, (set(), set()))
            self.assertEqual(result_requirements, {})

            self.assertEqual(
                names_output.read().strip(),
                "NO DIFFERENCES IN REGARDS TO ELEMENT NAMES"
            )

            self.assertEqual(
                requirements_output.read().strip(),
                "NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS"
            )

if __name__ == "__main__":
    unittest.main()
