# SVCE Training 2026 — Gen AI Testing

Training materials, class notes, and Python practice scripts covering Software Testing, STLC, Requirement Analysis, Test Planning, and Test Case Design Techniques.

## Repository Structure

```text
svce_training26/
├── ClassNotes/
│   ├── Gen AI Testing – Day 1 Software Testing & STLC.pdf
│   ├── Gen AI Testing – Day 2 Requirement Analysis & Test Planning.pdf
│   └── Gen AI Testing – Day 3 Test Case Design Techniques.pdf
├── Day1/
│   ├── app.py      # Basic arithmetic calculator with input check
│   └── app2.py     # Print integer range between two user-entered numbers
├── Day2/
│   ├── app1.py     # String cleaning and inspection (strip, title, replace, startswith)
│   ├── app2.py     # Test case ID slicing (e.g., TC_LOGIN_007)
│   ├── app3.py     # List operations, string splitting, and tuple immutability example
│   ├── task1.py    # Normalize bug/cart title string (strip and uppercase)
│   ├── task2.py    # Extract year and issue number from bug ID (BUG-2026-0457)
│   ├── task3.py    # Calculate total PASS count and pass percentage from test results
│   ├── task4.py    # Simple assertion check for expected text in an answer
│   └── task5.py    # Split requirement IDs and enumerate their positions
└── Day3/
    └── 1.py        # Dataset-driven login validation check (PASS/FAIL)
```

## Prerequisites

- Python 3.8 or higher

## Running the Scripts

Clone the repository and run any script with Python:

```bash
git clone https://github.com/ratnadipt/svce_training26.git
cd svce_training26
python Day3/1.py
```

Replace `Day3/1.py` with any script from `Day1/`, `Day2/`, or `Day3/`.
