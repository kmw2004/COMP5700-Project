# COMP5700-Project  
Secure Software Process project for Fall 2026  
Due: December 1, 2026 @ 11:59PM (CST)  
# Group Members   
**Member 1:** Kumi Weilbacher  
- **Student ID:** 904252139  
- **AU Email:** kmw0168@auburn.edu  
- **Contributions:** Task 1 & Task 2  

**Member 2:** Colin Loosier
- **Student ID:** 904321833
- **AU Email:** crl0077@auburn.edu
- **Contributions:** Task 3 & Task 4  
# LLM Used
**Gemma3-1b** (Task 1-Extractor) used to detect KDEs and requirements from the CIS Docker Benchmark documents
#Project Description
**General process**: Analyzing modifications and comparisons of the CIS Docker Benchmark documents by examining Key Data Elements (KDEs) and requirements and extracted data to further identify differences.  
Four tasks are carried out in this project, starting with:  
- **Extractor**- Extracts KDEs and requirements information from the input documents using three prompt types: zero-shot, few-shot, and chain-of-thought. YAML files are outputted here.  
- **Comparator** - YAML file analysis to identify differences from KDE and requirements information given. TEXT files are outputted here.  
- **Executor** - Mapping of differences to Hadolint rules, uses a Dockerfiles ZIP to scan results, and CSV file generation with *FilePath*, *DefaultSeverity*, *RULEID*, and *COUNT* as headers.  
- **Repository Organization** - Overall GitHub structure containing our project workload with the creation of requirements.txt file and a binary to run the documents as input  
# Running and Testing Process

## Local Project Setup and Testing Instructions (Local)

### Step 1: Install Required Software

- Python 3.12: https://www.python.org/downloads/
- Git: https://git-scm.com/downloads
- Ollama: https://ollama.com/download
- Hadolint 2.15.1: https://github.com/hadolint/hadolint/releases/tag/v2.15.1

### Step 2: Clone the Repository

Open Windows PowerShell and run the following commands:

git clone https://github.com/kmw2004/COMP5700-Project.git

cd COMP5700-Project

git switch main

### Step 3: Create a Virtual Environment

python -m venv .venv

### Step 4: Install Dependencies

.\.venv\Scripts\python.exe -m pip install -r requirements.txt

.\.venv\Scripts\python.exe -m pip check

### Step 5: Install Gemma 3 1B

ollama pull gemma3:1b

ollama list

Make sure Ollama is running before continuing.

### Step 6: Set Up Hadolint

Download Hadolint 2.15.1 for Windows, rename the downloaded file to hadolint.exe, and place it in the project root directory.

Verify the installation:

.\hadolint.exe --version

### Step 7: Add the Required Project Files

Download the instructor-provided benchmark PDFs and place them in the project root directory.

- docker-cis-v0.pdf
- docker-cis-v1.pdf
- docker-cis-v2.pdf

Extract the provided dockerfiles.zip dataset into a folder named dockerfiles in the project root directory. Exclude the __MACOSX metadata folder.

### Step 8: Run All Unit Tests

.\.venv\Scripts\python.exe -m pytest tests -v

Verify that all unit tests pass.

### Step 9: Enable Automatic Local Testing

git config core.hooksPath .githooks

This enables automated unit testing following Git pulls that perform a merge.

### Step 10: Create a Small Validation Dataset

New-Item -ItemType Directory -Force .\dockerfiles_validation

Get-ChildItem .\dockerfiles -File -Recurse -Filter "*Dockerfile*" | Select-Object -First 100 | Copy-Item -Destination .\dockerfiles_validation

### Step 11: Run the Complete Python Program

.\.venv\Scripts\python.exe main.py docker-cis-v0.pdf docker-cis-v1.pdf dockerfiles_validation

### Step 12: Test the Executable

Verify that the executable is accessible:

.\dist\COMP5700.exe --help

Run each of the following five required test cases separately.

**Test Case 1: Version 0 and Version 1**

.\dist\COMP5700.exe docker-cis-v0.pdf docker-cis-v1.pdf dockerfiles_validation

**Test Case 2: Version 0 and Version 2**

.\dist\COMP5700.exe docker-cis-v0.pdf docker-cis-v2.pdf dockerfiles_validation

**Test Case 3: Version 1 and Version 2**

.\dist\COMP5700.exe docker-cis-v1.pdf docker-cis-v2.pdf dockerfiles_validation

**Test Case 4: Version 1 and Version 1**

.\dist\COMP5700.exe docker-cis-v1.pdf docker-cis-v1.pdf dockerfiles_validation

**Test Case 5: Version 2 and Version 2**

.\dist\COMP5700.exe docker-cis-v2.pdf docker-cis-v2.pdf dockerfiles_validation

Move the outputs folder before each new execution, including before the first executable test, to preserve previous results and prevent checkpoint reuse.

Move-Item .\outputs "..\outputs-backup-$(Get-Date -Format yyyyMMdd-HHmmss)"

### Step 13: Run the Complete Dockerfiles Dataset

.\dist\COMP5700.exe docker-cis-v0.pdf docker-cis-v1.pdf dockerfiles

Alternatively, run the Python program:

.\.venv\Scripts\python.exe main.py docker-cis-v0.pdf docker-cis-v1.pdf dockerfiles

The complete dataset scan may take several hours.

### Step 14: Verify the Generated Results

The generated results can be found in the following directories:

- outputs/zero-shot/
- outputs/few-shot/
- outputs/chain-of-thought/

View the generated CSV files using the following commands:

Get-Content .\outputs\zero-shot\results.csv -TotalCount 5

Get-Content .\outputs\few-shot\results.csv -TotalCount 5

Get-Content .\outputs\chain-of-thought\results.csv -TotalCount 5

Each CSV file should contain the following four columns:

- FilePath
- DefaultSeverity
- RULEID
- COUNT

### Step 15: Verify Automated Testing Through GitHub

1. Navigate to https://github.com/kmw2004/COMP5700-Project.
2. Click the Actions tab.
3. Select Automated Project Tests.
4. Open the latest workflow run for the main branch.
5. Select the test job.
6. Expand Run all project tests.
7. Verify that all unit tests passed.

# AI Disclosure Statement
The author(s) would like to acknowledge the use of ChatGPT a language model developed by OpenAI, in the preparation of this assignment. ChatGPT was used in the following way(s) in this assignment: installation, troubleshooting, helper functions, and resolving unanticipated issues and errors throughout this project. Other sources that focus on Python syntax, code structure, Gemma3-1b, etc. are provided in the source codes in their respective code blocks.
