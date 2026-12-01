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
How to run Task 3 and 4

1.Download my tasks-3-4 branch.

2.Install the requirements.txt dependencies.

3.Run python -m pytest tests -v.

4.Test main.py and the executable.

5.Verify all five required PDF combinations.

6.Check the generated CSV files and rule mappings.

7.Integrate my branch with your latest changes on main.

8.Rerun the tests and rebuild the executable after merging.

9.Run the complete Dockerfiles dataset and generate the final CSV deliverables.

I already tested the Python program and executable using 100 official Dockerfiles. The full dataset scan is still pending. My branch is also 20 commits behind main, so hopefully it still works in the main branch.  

# AI Disclosure Statement
The author(s) would like to acknowledge the use of ChatGPT a language model developed by OpenAI, in the preparation of this assignment. ChatGPT was used in the following way(s) in this assignment: installation, troubleshooting, helper functions, and resolving unanticipated issues and errors throughout this project. Other sources that focus on Python syntax, code structure, Gemma3-1b, etc. are provided in the source codes in their respective code blocks.
