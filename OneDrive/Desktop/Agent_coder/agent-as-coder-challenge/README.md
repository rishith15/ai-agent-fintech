# Agent-as-Coder Challenge

This project implements an autonomous agent that generates custom bank statement PDF parsers. The agent is capable of planning, generating code, running tests, observing results, and self-fixing the parser up to three attempts. 

## Project Structure

```
agent-as-coder-challenge
├── src
│   ├── agent.py                # Implements the autonomous agent
│   ├── parsers
│   │   ├── __init__.py         # Initializes the parsers module
│   │   └── bank_statement_parser.py  # Auto-generated bank statement parser
│   ├── utils
│   │   └── pdf_utils.py        # Utility functions for handling PDF files
│   └── requirements.txt        # Required libraries for the project
├── tests
│   ├── test_agent.py           # Tests for the agent's functionality
│   └── test_bank_statement_parser.py  # Tests for the bank statement parser
├── README.md                   # Project instructions and overview
└── .gitignore                  # Files and directories to be ignored by Git
```

## Getting Started

Follow these steps to run the project:

1. **Clone the repository**: 
   ```
   git clone <repository-url>
   cd agent-as-coder-challenge
   ```

2. **Set up a virtual environment** (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the required libraries**:
   ```
   pip install -r src/requirements.txt
   ```

4. **Run the agent**:
   ```
   python src/agent.py --target <bank>
   ```

5. **Run the tests**:
   ```
   pytest tests/
   ```

## Overview Diagram

The agent operates in a loop consisting of the following steps:

1. **Planning**: Determine the requirements for the parser based on the specified bank.
2. **Generating Code**: Create the parser code dynamically.
3. **Running Tests**: Execute tests to validate the generated parser.
4. **Observing Results**: Analyze the test results to identify issues.
5. **Self-Fixing**: Attempt to correct any issues up to three times.

This project aims to streamline the process of creating bank statement parsers, making it easier to handle various formats and structures.