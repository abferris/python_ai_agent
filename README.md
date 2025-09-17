# Python AI Agent
**Author:** Aaron Ferris
**Github:** [github.com/abferris](https://github.com/abferris)
**Version:** 1.0

## Objective

The learning goals of this project are:

- Introduce you to multi-directory Python projects
- Understand how the AI tools that you'll almost certainly use on the job actually work under the hood
- Practice your Python and functional programming skills
- The goal is not to build an Language Learning Model from scratch, but to instead use a pre-trained LLM to build an agent from scratch.

Using a boot.dev walkthrough for how to do this. May come with customizations later, but for now just following.


## Disclaimer

 This AI agent is made for learning purposes. At current stage, it does not have the security and safety features that a production AI agent would have. 

## Pre-Requirement Installs

- python 
    - https://www.python.org/downloads/
- pip installer
    - https://pip.pypa.io/en/stable/installation/
- uv
    - pip install uv
- google-genai
    - uv add google-genai==1.12.1
- dotenv
    - uv add python-dotenv
- using google ai studio

## Projects Encapsulated Inside

- base language learning model
  - /main.py
- Calculator Project
    - /calculator/
    - this is used for the agent to read, update and run
- Functions
    - /functions/
        - get_files_content



## Running Instructions

- run from the folder base
- get a gemini account from [Google AI Studio](https://aistudio.google.com/) and save the api key
- create a .env file in the base folder
    - add the below line inside of that folder, with the api key instead of api_key_value
    - GEMINI_API_KEY="api_key_value"
- basic run
    - python3 main.py "prompt"
- optional parameters
    - --help
        - will show the help text for prompts
        - will also show if you run python3 main.py
    - --verbose
        - will show all of the details about submitting prompt
            - prompt
            - tokens used for submission
            - tokens used for response
            - repsonse
    - --max_tokens
        - number of tokens set for the response to use maximum
        - expecting int
        - default value = 80
        - usage --max_tokens = 120
- behind the scenes
    - adding to every prompt
        - n\nPlease have a complete answer with no cut off sentences using {args.max_tokens}
        - this tries to ensure that you get full prompts which are by default not too long, but can be made long, and will not be cut off mid-sentence
    - using the free gemini model

## Folder Structure
aiagent
├── calculator
│   ├── lorem.txt (test file result of writing)
│   ├── main.py
│   ├── pkg
│   |   ├── \_\_init__.py
│   │   ├── calculator.py
│   │   ├── morelorem.txt (test file result of writing)
│   │   └── render.py
│   ├── tests.py
|   ├── \_\_init__.py
│   └── README.md
├── functions
|   ├── \_\_init__.py
|   ├── tests.py
│   ├── get_files_content.py
│   ├── get_files_info.py
│   ├── README.md
│   └── write_files.py
├── main.py
├── \_\_init__.py
├── pyproject.toml
├── README.md
└── uv.lock