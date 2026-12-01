# Task-2: Comparator
import yaml
import os

# Create a function that automatically takes the two YAML files as input from the Task-1.
def load_yaml_files(file1, file2):
    if not os.path.isfile(file1):
        raise FileNotFoundError(f"Cannot find file: {file1}")

    if not os.path.isfile(file2):
        raise FileNotFoundError(f"Cannot find file: {file2}")

    with open(file1, "r", encoding="utf-8") as f:
        data1 = yaml.safe_load(f)

    with open(file2, "r", encoding="utf-8") as f:
        data2 = yaml.safe_load(f)

    return data1, data2

# Function to compare KDE names and write differences to a text file
def compare_names(data1, data2, output_path):
    names1 = {element["name"] for element in data1.values()}
    names2 = {element["name"] for element in data2.values()}

    only_in_file1 = names1 - names2
    only_in_file2 = names2 - names1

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

# Function to compare KDE requirements and write differences to a text file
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

    with open(output_path, "w", encoding="utf-8") as f:
        if not differences:
            f.write("NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS\n")
        else:
            for name in sorted(differences):
                f.write(f"{name}\n")

                for req in sorted(differences[name]["only_in_file1"]):
                    f.write(f"{name},{req}\n")

                for req in sorted(differences[name]["only_in_file2"]):
                    f.write(f"{name},{req}\n")

                f.write("\n")

    return differences
