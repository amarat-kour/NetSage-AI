# 🌐 NetSage AI

**AI-Assisted Network Troubleshooting Prototype**

NetSage AI is a Streamlit-based network troubleshooting prototype that uses
case data, symptoms, topology notes, and show-command evidence to produce
rule-based diagnostic suggestions. A human reviewer remains in the loop before
a proposed remediation is accepted.

## Features

- Troubleshooting case selection
- Severity, OSI layer, and concept display
- Symptom, topology, and show-command evidence
- Deterministic rule-based diagnosis
- Confidence indication
- Suggested next diagnostic command
- Suggested remediation steps
- Human review: Pending, Accepted, Edited, Rejected

## How It Works

1. Select a troubleshooting case from `cases.csv`.
2. Review the case context and command evidence.
3. `checker.py` evaluates the evidence using the project's rules.
4. The app displays the likely root cause, confidence, evidence, next command,
   and suggested fix steps.
5. A human reviewer decides whether the diagnosis is accepted, edited, or rejected.

## Project Structure

```text
NetSage-AI/
├── app.py
├── checker.py
├── cases.csv
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
```

## Tech Stack

- Python
- Streamlit
- Pandas
- CSV

## Run Locally

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd NetSage-AI
pip install -r requirements.txt
streamlit run app.py
```

## Links

- GitHub: `<ADD_GITHUB_REPOSITORY_LINK>`
- Live Demo: `<ADD_STREAMLIT_LINK>`

## Project Note

The current implementation uses deterministic rule-based diagnosis with a
Human-in-the-Loop review workflow. It does not claim an ML model or LLM where
one is not present in the supplied implementation.

## Author

**Amrat Kour**  
BCA (AIDA), LNCT University, Bhopal
