This Markdown file contains three sections of the following prompt types: zero-shot, few-shot, and chain of thought. Each have a purpose of identifying Key Data Elements (KDEs) and their requirements derived from the given CIS Docker documents.

The following prompt types are explained in detail below along with how they are used in Task 1's source code extractor.py.

**1. Zero-shot Prompt**  
Prompt: 
Identify all key data elements (KDEs) in the given CIS Docker Benchmark document.

For each KDE:
- Give its name.
- Provide all requirements associated with the KDE.

Return results in this particular structure:
- name
- requirements

**Key Rule:** List KDEs and requirements within the scope of the CIS Docker Benchmark document. Do not generate any KDE or requirement information that the document does not mention. Provide information explicitly discussed in the given Docker document.

This prompt was used as a function called zero_shot_prompt() in extractor.py.

**2. Few-shot Prompt**  
Prompt:

Identify all key data elements (KDEs) in the given CIS Docker Benchmark document.

For each KDE:
- Give its name.
- Provide all requirements associated with the KDE.

To clarify the structure of the output, here is a placeholder example of what is expected.

Example:
name: Example Element
requirements:
- Example req1
- Example req2

**Key Rule:** List KDEs and requirements within the scope of the CIS Docker Benchmark document. Do not generate any KDE or requirement that the document does not mention. Provide information explicitly discussed in the given Docker document.

This prompt was used as a function called few_shot_prompt() in extractor.py.

**3. Chain-of-Thought Prompt**  
Prompt:
Identify all key data elements (KDEs) in the given CIS Docker Benchmark document.

Provided below are simple steps to follow in explicitly detecting KDEs that are discussed in the document.  
a) Identify potential KDEs mentioned.  
b) Search for relevant requirements associated with each KDE.  
c) For each requirement, verify that each is supported by the document.  
d) Remove any discrepancies such as duplicates for well-structured results.  

For each KDE:
- Give its name.
- Provide all relevant requirements.

Results should be returned in the structure below:  
- name:  
- requirements:
  - req1
  - req2
  - req3

**Key Rule:** List KDEs and requirements within the scope of the CIS Docker Benchmark document. Do not generate any KDE or requirement information that the document does not mention. Provide information explicitly discussed in the given Docker document.

This prompt was used as a function called chain_of_thought() in extractor.py.
