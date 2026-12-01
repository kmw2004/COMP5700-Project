# Task-2: Comparator
# The author, Kumi Weilbacher, would like to acknowledge the use of ChatGPT which was created by OpenAI to assist with managing YAML files, function guidance and syntax, and implementation.
# Additional sources are provided below.
import yaml
import os

# FUNCTION 1: Create a function that automatically takes the two YAML files as input from the Task-1.
def load_yaml_files(file1, file2):
    # File validation
    if not os.path.isfile(file1):
        raise FileNotFoundError(f"Cannot find file: {file1}")

    if not os.path.isfile(file2):
        raise FileNotFoundError(f"Cannot find file: {file2}")

    # Source: https://www.freecodecamp.org/news/with-open-in-python-with-statement-syntax-example/

    with open(file1, "r", encoding="utf-8") as f:

        data1 = yaml.safe_load(f)

    with open(file2, "r", encoding="utf-8") as f:
        data2 = yaml.safe_load(f)

    return data1, data2

# FUNCTION 2: Create a function that identifies differences in the two YAML files with respect to names of key data elements.
def compare_names(data1, data2, output_path):
    names1 = {element["name"] for element in data1.values()}
    names2 = {element["name"] for element in data2.values()}

    only_in_file1 = names1 - names2
    only_in_file2 = names2 - names1

    # Output of the function will be a TEXT file with the names of the elements that are different across the two YAML files as input.

        # If there are no differences, then report 'NO DIFFERENCES IN REGARDS TO ELEMENT NAMES' in a TEXT file.

    with open(output_path, "w", encoding="utf-8") as f:

        if not only_in_file1 and not only_in_file2:
            f.write("NO DIFFERENCES IN REGARDS TO ELEMENT NAMES\n")
        else:
            f.write("Only in File 1:\n")
            for name in sorted(only_in_file1):
                f.write(name + "\n")

            f.write("\nOnly in File 2:\n")
            for name in sorted(only_in_file2):
                f.write(name + "\n")

    return only_in_file1, only_in_file2

# FUNCTION 3: Create a function that identifies differences in the two YAML files with respect to names of key data requirements.
# Output of the function will be a TEXT file with the names of the elements that are different across the two YAML files as input along with their requirements.
def compare_requirements(data1, data2, output_path):
    requirements1 = {
        element["name"]: set(element["requirements"])
        for element in data1.values()
    }

    requirements2 = {
        element["name"]: set(element["requirements"])
        for element in data2.values()
    }

    differences = {}

    all_names = set(requirements1) | set(requirements2)

    for name in all_names:
        req1 = requirements1.get(name, set())
        req2 = requirements2.get(name, set())

        if req1 != req2:
            differences[name] = {
                "only_in_file1": req1 - req2,
                "only_in_file2": req2 - req1
            }

    # If there are no differences, then report 'NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS' in a TEXT file.

    with open(output_path, "w", encoding="utf-8") as f:

        if not differences:
            f.write("NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS\n")
        else:
            for name in sorted(differences):

                for req in sorted(differences[name]["only_in_file1"]):
                    f.write(f"{name},{req}\n")

                for req in sorted(differences[name]["only_in_file2"]):
                    f.write(f"{name},{req}\n")

                f.write("\n")

    return differences
