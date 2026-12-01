
# Task-3: Executor

import os
import re
import subprocess
import json
import pandas as pd
from pathlib import Path


# Function 1: Read the two TXT files from Task 2
def read_input_files(file1, file2):

    if not os.path.isfile(file1):
        raise FileNotFoundError(f"Cannot find file: {file1}")

    if not os.path.isfile(file2):
        raise FileNotFoundError(f"Cannot find file: {file2}")

    with open(file1, "r", encoding="utf-8") as f:
        data1 = f.read()

    with open(file2, "r", encoding="utf-8") as f:
        data2 = f.read()

    return data1, data2



# Function 2: Map differences to Hadolint rules
def map_hadolint_rules(data1, data2, output_path):

    no_names = (
        data1.strip()
        == "NO DIFFERENCES IN REGARDS TO ELEMENT NAMES"
    )

    no_requirements = (
        data2.strip()
        == "NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS"
    )

    if no_names and no_requirements:
        result = "NO DIFFERENCES FOUND"

    else:
        text = ""

        if not no_names:
            text += data1.lower() + "\n"

        if not no_requirements:
            text += data2.lower()

        
        rule_mapping = {
            "DL3002": [
                r"container process runs as a non.root user",
                r"container.*run as a non.root user",
                r"dockerfile.*non.root user",
                r"user instruction.*non.root"
            ],
            "DL3004": [
                r"avoid.*sudo",
                r"do not use sudo",
                r"dockerfile.*sudo"
            ],
            "DL3006": [
                r"tagged for specific versions",
                r"explicit.*image tag",
                r"pin.*image version"
            ],
            "DL3007": [
                r"tagged for specific versions",
                r"avoid.*latest.*tag",
                r"do not use.*latest.*tag"
            ],
            "DL3012": [
                r"multiple healthchecks",
                r"multiple health checks",
                r"only one healthcheck"
            ],
            "DL3015": [
                r"no-install-recommends",
                r"avoid installing unnecessary packages"
            ],
            "DL3020": [
                r"copy instead of add",
                r"prefer copy over add"
            ],
            "DL3026": [
                r"trusted registr",
                r"allowed registr",
                r"approved registr"
            ]
        }


        matched_rules = set()

        for rule, patterns in rule_mapping.items():
            for pattern in patterns:
                if re.search(pattern, text):
                    matched_rules.add(rule)

        if matched_rules:
            result = "\n".join(sorted(matched_rules))
        else:
            result = "NO MAPPING FOUND"

    Path(output_path).write_text(
        result + "\n",
        encoding="utf-8"
    )

    return result



# Function 3: Execute Hadolint
def execute_hadolint(rules_file, dockerfiles_folder,
                     hadolint_path="./hadolint.exe"):

    rules = Path(rules_file).read_text(
        encoding="utf-8"
    ).strip()

    run_all = rules in [
        "NO DIFFERENCES FOUND",
        "NO MAPPING FOUND"
    ]

    selected_rules = set(rules.splitlines())
    
    all_hadolint_rules = {
        "DL1001",
        "DL3000", "DL3001", "DL3002", "DL3003",
        "DL3004", "DL3006", "DL3007", "DL3008",
        "DL3009", "DL3010", "DL3011", "DL3012",
        "DL3013", "DL3014", "DL3015", "DL3016",
        "DL3018", "DL3019", "DL3020", "DL3021",
        "DL3022", "DL3023", "DL3024", "DL3025",
        "DL3026", "DL3027", "DL3028", "DL3029",
        "DL3030", "DL3032", "DL3033", "DL3034",
        "DL3035", "DL3036", "DL3037", "DL3038",
        "DL3040", "DL3041", "DL3042", "DL3043",
        "DL3044", "DL3045", "DL3046", "DL3047",
        "DL3048", "DL3049", "DL3050", "DL3051",
        "DL3052", "DL3053", "DL3054", "DL3055",
        "DL3056", "DL3057", "DL3058", "DL3059",
        "DL3060", "DL3061", "DL3062", "DL3063",
        "DL3064", "DL3065", "DL3066", "DL3067",
        "DL4000", "DL4001", "DL4003", "DL4004",
        "DL4005", "DL4006"
    }

    ignored_rules = all_hadolint_rules - selected_rules


    folder = Path(dockerfiles_folder)

    if not folder.is_dir():
        raise FileNotFoundError(
            f"Cannot find folder: {folder}"
        )

    results = []

    dockerfiles = [
        file for file in folder.rglob("*")
        if file.is_file()
        and "dockerfile" in file.name.lower()
    ]

    if not dockerfiles:
        raise ValueError("No Dockerfiles found")

    
    batch_size = 100
    total_files = len(dockerfiles)

    print(f"Scanning {total_files} Dockerfiles...", flush=True)

    for start in range(0, total_files, batch_size):
        batch = dockerfiles[start:start + batch_size]

        command = [hadolint_path, "--format", "json", "--no-fail"]

        if not run_all:
            for rule in sorted(ignored_rules):
                command.extend(["--ignore", rule])

        command.extend(str(file) for file in batch)

        process = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True
        )

        findings = json.loads(process.stdout)

        for finding in findings:
            rule_id = finding["code"]

            if run_all or rule_id in selected_rules:
                results.append({
                    "FilePath": str(Path(finding["file"])),
                    "DefaultSeverity": finding["level"],
                    "RULEID": rule_id,
                    "COUNT": 1
                })

        completed = min(start + batch_size, total_files)

        if completed % 1000 == 0 or completed == total_files:
            percent = completed / total_files * 100

            print(
                f"Scanned {completed}/{total_files} "
                f"({percent:.2f}%)",
                flush=True
            )

    columns = [
        "FilePath",
        "DefaultSeverity",
        "RULEID",
        "COUNT"
    ]

    df = pd.DataFrame(results, columns=columns)

    if not df.empty:
        df = df.groupby(
            ["FilePath", "DefaultSeverity", "RULEID"],
            as_index=False
        )["COUNT"].sum()

    return df



# Function 4: Generate CSV report
def generate_csv(df, output_path):

    columns = [
        "FilePath",
        "DefaultSeverity",
        "RULEID",
        "COUNT"
    ]

    for column in columns:
        if column not in df.columns:
            raise ValueError(
                f"Missing required column: {column}"
            )

    df[columns].to_csv(
        output_path,
        index=False
    )

    return output_path
