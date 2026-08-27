# NetSage AI

### AI-Assisted Network Troubleshooting

NetSage AI is a rule-based network troubleshooting application built with Python and Streamlit. It helps identify likely network faults by analyzing troubleshooting cases, reported symptoms, topology information, and show-command evidence.

The application provides suggested root causes, confidence levels, next diagnostic commands, and troubleshooting steps. Every diagnosis is designed to be reviewed by a human before accepting any remediation.

## 🚀 Live Demo

[NetSage AI](https://netsage-ai-mnuamzkmhdefhtu4urvwbw.streamlit.app/)

## 📌 Project Overview

Network troubleshooting often requires analyzing multiple pieces of information such as symptoms, interface status, VLAN details, routing information, DHCP information, and access-control evidence.

NetSage AI provides a simple interactive interface for reviewing network troubleshooting cases and generating an assisted diagnosis.

The application uses predefined troubleshooting rules to match available evidence with common network fault categories.

### Supported Troubleshooting Areas

* Administrative interface shutdown
* VLAN-related issues
* Routing issues
* DHCP-related issues
* ACL-related issues
* General cases requiring additional evidence

## ✨ Key Features

* 🌐 Interactive network troubleshooting dashboard
* 📋 Case selection from a structured CSV dataset
* 🔍 Symptom and show-command evidence analysis
* 🤖 Rule-based assisted diagnosis
* 🎯 Confidence indication for suggested diagnosis
* 🛠️ Suggested troubleshooting and remediation steps
* 💻 Recommended next diagnostic command
* 👤 Human-in-the-loop review
* 📊 Clear presentation of network case information
* ⚡ Lightweight Streamlit-based interface

## 🛠️ Technologies Used

* **Python** — Core programming language
* **Streamlit** — Interactive web application
* **Pandas** — Loading and handling troubleshooting case data
* **CSV** — Structured case dataset
* **Git & GitHub** — Version control and project hosting

## 🧠 How It Works

NetSage AI follows a rule-based troubleshooting workflow:

1. **Select a Case** — The user selects a troubleshooting case from the available dataset.
2. **Review Case Information** — Severity, OSI layer, concept, symptoms, and topology information are displayed.
3. **Examine Evidence** — Show-command output associated with the case is presented for analysis.
4. **Apply Troubleshooting Rules** — The application checks the available evidence against predefined rules.
5. **Generate Diagnosis** — A likely root cause, confidence level, and supporting evidence are provided.
6. **Suggest Next Command** — The application recommends an appropriate diagnostic command.
7. **Provide Fix Steps** — Suggested troubleshooting or remediation steps are displayed.
8. **Human Review** — A reviewer can mark the diagnosis as Pending, Accepted, Edited, or Rejected.

## 🔍 Diagnosis Logic

The current version uses predefined rules rather than a trained Machine Learning model.

For example:

* If show-command evidence contains **"administratively down"**, the application identifies a possible interface shutdown condition.
* If the symptom or evidence contains **"VLAN"**, it suggests a VLAN-related issue.
* If the symptom contains **"route"** or **"routing"**, it suggests a routing-related issue.
* If the symptom or evidence contains **"DHCP"**, it suggests a DHCP-related issue.
* If the symptom contains **"ACL"** or evidence contains **"access-list"**, it suggests an ACL-related issue.
* If no rule matches, the application recommends collecting additional network evidence.

This makes the current project a **rule-based network troubleshooting prototype**, rather than a Machine Learning anomaly-detection system.

## 👤 Human-in-the-Loop

NetSage AI is designed with human review as an important part of the troubleshooting process.

The application does not automatically apply network changes. Instead, it presents a suggested diagnosis and allows the reviewer to:

* Pending
* Accept
* Edit
* Reject

This approach keeps the final troubleshooting decision under human control.

## 📊 Dashboard Features

The dashboard allows users to:

* Select troubleshooting cases
* View case severity
* View the relevant OSI layer
* View the concept/category
* Read the reported network symptom
* Review topology information
* Examine show-command evidence
* View the suggested root cause
* Check diagnosis confidence
* View the recommended next command
* Review supporting evidence
* Follow suggested troubleshooting steps
* Record a human reviewer decision

## 🖼️ Screenshots

### Dashboard

![NetSage AI Dashboard](screenshots/Dashboard.png)

### Diagnosis

![NetSage AI Diagnosis](screenshots/Diagnosis.png)

## 📂 Project Structure

```text
NetSage-AI/
│
├── screenshots/
│   ├── Dashboard.png
│   └── Diagnosis.png
│
├── .gitignore
├── DATASET_NOTES.md
├── README.md
├── app.py
├── cases.csv
├── checker.py
└── requirements.txt
```

## 📄 Dataset

The troubleshooting cases are stored in `cases.csv`.

The dataset contains information used by the application, including:

* Case ID
* Severity
* OSI layer
* Concept tag
* Network symptom
* Topology note
* Show-command evidence
* Expected fault

Additional information about the dataset is available in `DATASET_NOTES.md`.

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/amarat-kour/NetSage-AI.git
cd NetSage-AI
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📦 Requirements

The project currently requires:

```text
streamlit
pandas
```

## 🔮 Future Enhancements

Future versions of NetSage AI could include:

* Machine Learning-based fault classification
* Larger network troubleshooting datasets
* Real-time network monitoring
* Automated anomaly detection
* More advanced network diagnosis rules
* Network topology visualization
* Additional Cisco show-command analysis
* Improved confidence scoring
* Automated troubleshooting reports
* Integration with network monitoring systems
* More detailed reviewer feedback and case history

## 🎯 Project Objectives

The main objectives of NetSage AI are:

1. Simplify network troubleshooting case analysis.
2. Connect network symptoms with relevant diagnostic evidence.
3. Provide structured troubleshooting suggestions.
4. Recommend useful next diagnostic commands.
5. Keep human review involved in the final diagnosis.
6. Demonstrate how rule-based reasoning can assist network troubleshooting.

## 👩‍💻 Author

**Amrta Kaur**

BCA (Artificial Intelligence & Data Analytics)
LNCT University, Bhopal

### Skills Demonstrated

`Python` · `Streamlit` · `Pandas` · `Data Analysis` · `Network Troubleshooting` · `GitHub`

## 📜 License

This project is developed for educational and portfolio purposes.
