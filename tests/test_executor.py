
from src.executor import read_input_files


# Test Function 1
def test_read_input_files(tmp_path):

    file1 = tmp_path / "names.txt"
    file2 = tmp_path / "requirements.txt"

    file1.write_text(
        "NO DIFFERENCES IN REGARDS TO ELEMENT NAMES",
        encoding="utf-8"
    )

    file2.write_text(
        "NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS",
        encoding="utf-8"
    )

    data1, data2 = read_input_files(file1, file2)

    assert data1 == "NO DIFFERENCES IN REGARDS TO ELEMENT NAMES"

    assert data2 == "NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS"



# Test Function 2
def test_map_hadolint_rules(tmp_path):

    from src.executor import map_hadolint_rules

    output = tmp_path / "rules.txt"

    # Scenario 1: No differences
    result = map_hadolint_rules(
        "NO DIFFERENCES IN REGARDS TO ELEMENT NAMES",
        "NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS",
        output
    )

    assert result == "NO DIFFERENCES FOUND"

        # Scenario 2: Matching rule
    result = map_hadolint_rules(
        "Dockerfile User",
        "Ensure the container process runs as a non-root user",
        output
    )

    assert result == "DL3002"

    # Scenario 3: Unrelated daemon requirement
    result = map_hadolint_rules(
        "Docker daemon",
        "Run the Docker daemon as a non-root user",
        output
    )

    assert result == "NO MAPPING FOUND"

    # Scenario 3: No matching rule
    result = map_hadolint_rules(
        "Host Security",
        "Configure host firewall settings",
        output
    )

    assert result == "NO MAPPING FOUND"



# Test Function 3
def test_execute_hadolint(tmp_path):

    from src.executor import execute_hadolint

    rules_file = tmp_path / "rules.txt"

    rules_file.write_text(
        "NO DIFFERENCES FOUND",
        encoding="utf-8"
    )

    dockerfile = tmp_path / "Dockerfile"

    dockerfile.write_text(
        "FROM ubuntu:latest\n",
        encoding="utf-8"
    )

    df = execute_hadolint(
        rules_file,
        tmp_path
    )

    assert not df.empty

    assert "DL3007" in df["RULEID"].values

    assert list(df.columns) == [
        "FilePath",
        "DefaultSeverity",
        "RULEID",
        "COUNT"
    ]

    # Verify selected-rule filtering
    rules_file.write_text(
        "DL3007",
        encoding="utf-8"
    )

    df = execute_hadolint(
        rules_file,
        tmp_path
    )

    assert set(df["RULEID"]) == {"DL3007"}



# Test Function 4
def test_generate_csv(tmp_path):

    import pandas as pd
    from src.executor import generate_csv

    df = pd.DataFrame({
        "FilePath": ["Dockerfile"],
        "DefaultSeverity": ["warning"],
        "RULEID": ["DL3007"],
        "COUNT": [1]
    })

    output = tmp_path / "results.csv"

    generate_csv(df, output)

    assert output.exists()

    saved_df = pd.read_csv(output)

    assert list(saved_df.columns) == [
        "FilePath",
        "DefaultSeverity",
        "RULEID",
        "COUNT"
    ]

    assert saved_df.equals(df)
