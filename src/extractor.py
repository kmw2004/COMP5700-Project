# Task-1: Extractor
# The author, Kumi Weilbacher acknowledges the use of ChatGPT which was created by OpenAI 
# to assist with additional helper functions provided in the code below (lines) as a way to ensure
# the extraction process proceeds smoothly given the number of pages per document along with
# adding checkpoints to view progress of the extraction, and also miscellaneous syntax.

# Additional resources are provided below as supplemental references to Python syntax and general implementation.
import os
import ollama
import pymupdf
import json
import yaml

# FUNCTION 1: Create a function that automatically takes two documents as input
# and applies adequate input validation measures.
# Reference: 
def valid_pdfs(pdf1, pdf2):
    if not os.path.isfile(pdf1):
        raise FileNotFoundError(f"Cannot find file: {pdf1}")

    if not os.path.isfile(pdf2):
        raise FileNotFoundError(f"Cannot find file: {pdf2}")

    if not pdf1.lower().endswith(".pdf"):
        raise ValueError("First input file must be a PDF.")

    if not pdf2.lower().endswith(".pdf"):
        raise ValueError("Second input file must be a PDF.")

    return True

# FUNCTION 2: Create a function that constructs a zero-shot prompt to identify
# key data elements in the two input documents. Output will be a string.
# Reference: 
def zero_shot_prompt():
    prompt = """
    Identify all key data elements (KDEs) in the given CIS Docker Benchmark document.

    For each KDE:
    - Give its name and
    - Provide all requirements associated with the KDE.

    Return results in this particular structure:
    - name
    - requirements

    KEY RULE:
    A key thing to note, please list KDEs and requirements within
    the scope of the CIS Docker Benchmark document.
    Do not generate any KDE or requirement information that the
    document does not mention whether you made one up or created
    KDEs or requirements. Provide information explicitly discussed
    in the given Docker document.
    """
    return prompt


# FUNCTION 4: Create a function that constructs a few-shot prompt to identify
# key data elements in the two input documents. Output will be a string.
# Reference: 
def few_shot_prompt():
    prompt = """
    Identify all key data elements (KDEs) in the given CIS Docker Benchmark document.

    For each KDE:
    - Give its name and
    - Provide all requirements associated with the KDE.

    To clarify the structure of the output, here is a placeholder
    example of what is expected.

    Example:
    name: Example Element
    requirements:
        - Example req1
        - Example req2

    KEY RULE:
    A key thing to note, please list KDEs and requirements within
    the scope of the CIS Docker Benchmark document.
    Do not generate any KDE or requirement that the document does
    not mention whether you made one up or created KDEs or requirements.
    Provide information explicitly discussed in the given Docker document.
    """
    return prompt


# FUNCTION 6: Create a function that constructs a chain-of-thought prompt to identify
# key data elements in the two input documents. Output will be a string.
# Reference: 
def chain_of_thought():
    prompt = """
    Identify all key data elements (KDEs) in the given CIS Docker Benchmark document.

    Provided below are simple steps to follow in explicitly detecting
    KDEs that are discussed in the document.

    a) Identify potential KDEs mentioned.
    b) Search for relevant requirements associated with each KDE.
    c) For each requirement, verify that each is supported by the document.
    d) Remove any discrepancies such as duplicates for well-structured results.

    For each KDE:
    - Give its name and
    - Provide all relevant requirements

    Results should be returned in the structure below:
    name:
    requirements:
        - req1
        - req2
        - req3

    KEY RULE:
    A key thing to note, please list KDEs and requirements within
    the scope of the CIS Docker Benchmark document.
    Do not generate any KDE or requirement information that the
    document does not mention whether you made one up or created
    KDEs or requirements. Provide information explicitly discussed
    in the given Docker document.
    """
    return prompt

# Function to save LLM information and output to a text file
def save_llm_log(llm_name, prompt, prompt_type, output, log_path):

    with open(log_path, "a") as log:
        log.write("*LLM Name*\n")
        log.write(llm_name + "\n\n")

        log.write("*Prompt Used*\n")
        log.write(prompt + "\n\n")

        log.write("*Prompt Type*\n")
        log.write(prompt_type + "\n\n")

        log.write("*LLM Output*\n")
        log.write(output + "\n\n")

        log.write("=" * 60 + "\n\n")

# FUNCTION 5: Create a function that uses each of the constructed prompts to identify
# KDEs in the two input documents.
# This function must use the Gemma-3-1B LLM.
# One KDE can map to multiple requirements.
def get_kdes(document, prompt, prompt_type="zero-shot", log_path=None):
    request_prompt = (
        prompt +
        "\n\nReturn ONLY valid JSON using the below structure:\n"
        "{\n"
        '  "element1": {\n'
        '    "name": "KDE name",\n'
        '    "requirements": ["requirement1", "requirement2"]\n'
        '  }\n'
        "}\n\n"
        "If no KDEs found, return an empty JSON object: {}."
        "\n\nCIS Docker Benchmark Document Section:\n"
        + document
    )

    gemma_response = ollama.chat(
        model='gemma3:1b',
        format='json',
        options={
            'temperature': 0.1,
            'repeat_penalty': 1.1,
            'num_predict': 512
        },
        messages=[
            {
                'role': 'user',
                'content': request_prompt
            }
        ]
    )

    content = gemma_response['message']['content']

    if log_path:
        save_llm_log(
            "Gemma 3:1B",
            request_prompt,
            prompt_type,
            content,
            log_path
        )

    try:
        return json.loads(content)

    except json.JSONDecodeError as e:
        print(f"Warning: Invalid JSON returned by Gemma: {e}", flush=True)
        print("Skipping this section.", flush=True)
        return {}

# Helper function to extract contents from the provided PDF documents
def extract_contents(pdf_path):
    doc = pymupdf.open(pdf_path)
    doc_text = ""

    for page in doc:
        doc_text += page.get_text()

    doc.close()

    return doc_text


# Helper function to divide document pages into smaller sections
def split_pages(pdf_path, pages_per_section=5):
    doc = pymupdf.open(pdf_path)
    sections = []

    for start in range(0, len(doc), pages_per_section):
        end = min(start + pages_per_section, len(doc))
        section_text = ""

        for pg_num in range(start, end):
            section_text += doc[pg_num].get_text()

        sections.append(section_text)

    doc.close()

    return sections


# Helper function to further break down document text
def split_text(doc_text, char_size=2000):
    sects = []

    for start in range(0, len(doc_text), char_size):
        sects.append(doc_text[start:start + char_size])

    return sects


# Helper function that retrieves KDE results altogether
def combine_kdes(all_res):
    combined = {}

    for res in all_res:
        if not isinstance(res, dict):
            continue

        for el in res.values():
            if not isinstance(el, dict):
                continue

            name = el.get("name", "").strip()
            requirements = el.get("requirements", [])

            if not name:
                continue

            existing = None

            for item in combined.values():
                if item["name"].lower() == name.lower():
                    existing = item
                    break

            if existing:
                for req in requirements:
                    if req not in existing["requirements"]:
                        existing["requirements"].append(req)
            else:
                combined[f"element{len(combined) + 1}"] = {
                    "name": name,
                    "requirements": requirements
                }
    return combined

# Function to process document and get KDEs
def process_file(pdf_path, prompt, prompt_type="zero-shot"):
    if not os.path.isfile(pdf_path):
        raise FileNotFoundError(f"Cannot find file: {pdf_path}")

    if not pdf_path.lower().endswith(".pdf"):
        raise ValueError("Input file must be a PDF.")

    import time
    import hashlib

    start_time = time.time()

    doc_text = extract_contents(pdf_path)
    sections = split_text(doc_text)

    # Used to provide checkpoints during extraction
    prompt_id = hashlib.md5(prompt.encode()).hexdigest()[:6]

    filename = os.path.basename(pdf_path).replace(".pdf", "")
    checkpoint_path = f"outputs/{filename}-{prompt_id}-checkpoint.json"
    log_path = f"outputs/{filename}-{prompt_id}-llm-log.txt"

    os.makedirs("outputs", exist_ok=True)

    # Load previous progress if a checkpoint exists
    if os.path.exists(checkpoint_path):
        with open(checkpoint_path, "r") as f:
            checkpoint = json.load(f)

        all_res = checkpoint["results"]
        completed = checkpoint["completed"]

        print(f"Resuming from saved progress: {len(completed)} sections completed.")

    else:
        all_res = [None] * len(sections)
        completed = []

    for i, section in enumerate(sections):
        if i in completed:
            continue

        print(f"Processing section {i + 1}/{len(sections)}...", flush=True)

        result = get_kdes(section, prompt, prompt_type, log_path)
        all_res[i] = result
        completed.append(i)

        # Save progress
        with open(checkpoint_path, "w") as f:
            json.dump({
                "results": all_res,
                "completed": completed
            }, f, indent=2)

        # Save combined results
        current_results = [res for res in all_res if res is not None]
        combined = combine_kdes(current_results)

        partial_path = f"outputs/{filename}-{prompt_id}-partial.json"

        with open(partial_path, "w") as f:
            json.dump(combined, f, indent=2)

    final_res = combine_kdes(all_res)

    # save as YAML file
    yaml_path = f"outputs/{filename}-{prompt_id}-kdes.yaml"

    with open(yaml_path, "w") as f:
    	yaml.dump(final_res, f, sort_keys=False)

    print(f"YAML saved at: {yaml_path}")

    elapsed = time.time() - start_time

    print(f"Finished processing {len(sections)} sections.")
    print(f"Total time: {elapsed / 60:.2f} minutes.")
    print(f"Checkpoint saved at: {checkpoint_path}")

    return final_res

# Function to get process 2 files for comparison
def process_two_files(pdf1, pdf2, prompt, prompt_type="zero-shot"):
    valid_pdfs(pdf1, pdf2)

    result1 = process_file(pdf1, prompt, prompt_type)
    result2 = process_file(pdf2, prompt, prompt_type)

    return result1, result2
