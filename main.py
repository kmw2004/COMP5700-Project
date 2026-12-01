
# COMP5700 Semester Project
# Connect Tasks 1, 2, and 3

import argparse
from pathlib import Path

from src.extractor import (
    process_two_files,
    zero_shot_prompt,
    few_shot_prompt,
    chain_of_thought
)

from src.comparator import (
    compare_names,
    compare_requirements
)

from src.executor import (
    read_input_files,
    map_hadolint_rules,
    execute_hadolint,
    generate_csv
)


def main():

    parser = argparse.ArgumentParser(
        description="CIS Docker Security Analysis"
    )

    parser.add_argument("pdf1")
    parser.add_argument("pdf2")
    parser.add_argument("dockerfiles")

    parser.add_argument(
        "--hadolint",
        default="./hadolint.exe"
    )

    args = parser.parse_args()

    if not Path(args.dockerfiles).is_dir():
        parser.error("Dockerfiles folder not found")

    output_folder = Path("outputs")
    output_folder.mkdir(exist_ok=True)

    prompts = {
        "zero-shot": zero_shot_prompt(),
        "few-shot": few_shot_prompt(),
        "chain-of-thought": chain_of_thought()
    }

    for prompt_type, prompt in prompts.items():

        folder = output_folder / prompt_type
        folder.mkdir(exist_ok=True)

        print("\n================================")
        print("Prompt type:", prompt_type)
        print("================================")

        # Task 1: Extract KDEs
        print("Running Task 1...")

        data1, data2 = process_two_files(
            args.pdf1,
            args.pdf2,
            prompt,
            prompt_type
        )

        # Task 2: Compare documents
        print("Running Task 2...")

        names_file = folder / "names.txt"
        requirements_file = folder / "requirements.txt"

        compare_names(
            data1,
            data2,
            names_file
        )

        compare_requirements(
            data1,
            data2,
            requirements_file
        )

        # Task 3: Execute Hadolint
        print("Running Task 3...")

        rules_file = folder / "rules.txt"
        csv_file = folder / "results.csv"

        text1, text2 = read_input_files(
            names_file,
            requirements_file
        )

        map_hadolint_rules(
            text1,
            text2,
            rules_file
        )

        df = execute_hadolint(
            rules_file,
            args.dockerfiles,
            args.hadolint
        )

        generate_csv(df, csv_file)

        print("CSV saved to:", csv_file)

    print("\nAll tasks completed successfully!")


if __name__ == "__main__":
    main()
