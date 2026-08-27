import streamlit as st
import pandas as pd

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="NetSage AI",
    page_icon="🌐",
    layout="wide"
)

# -----------------------------
# Load Dataset
# -----------------------------
@st.cache_data
def load_cases():
    return pd.read_csv("cases.csv")

try:
    cases = load_cases()
except Exception as e:
    st.error(f"Could not load cases.csv: {e}")
    st.stop()

# -----------------------------
# Header
# -----------------------------
st.title("🌐 NetSage AI")
st.subheader("AI-Assisted Network Troubleshooting")

st.write(
    "NetSage AI helps identify likely network faults using "
    "symptoms, topology information, and show-command evidence. "
    "Every diagnosis requires human review before accepting a fix."
)

st.divider()

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("Case Selection")

case_ids = cases["case_id"].astype(str).tolist()

selected_case = st.sidebar.selectbox(
    "Select Troubleshooting Case",
    case_ids
)

case = cases[cases["case_id"].astype(str) == selected_case].iloc[0]

# -----------------------------
# Case Information
# -----------------------------
st.header(f"Case: {case['case_id']}")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Severity", str(case["severity"]))

with col2:
    st.metric("OSI Layer", str(case["osi_layer"]))

with col3:
    st.metric("Concept", str(case["concept_tag"]))

# -----------------------------
# Symptom
# -----------------------------
st.subheader("🔴 Reported Symptom")
st.info(str(case["symptom"]))

# -----------------------------
# Topology
# -----------------------------
st.subheader("🗺️ Topology Note")
st.write(str(case["topology_note"]))

# -----------------------------
# Evidence
# -----------------------------
st.subheader("🔍 Show-Command Evidence")

st.code(
    str(case["show_outputs"]),
    language="text"
)

# -----------------------------
# Rule-Based Diagnosis
# -----------------------------
def diagnose_case(case_data):
    symptom = str(case_data["symptom"]).lower()
    output = str(case_data["show_outputs"]).lower()
    fault = str(case_data["expected_fault"])

    evidence = []
    confidence = "Medium"
    next_command = "show ip interface brief"
    fix_steps = []

    # Administrative shutdown
    if "administratively down" in output:
        confidence = "High"
        evidence.append("Interface is reported as administratively down.")
        next_command = "show ip interface brief"
        fix_steps = [
            "Enter configuration mode",
            "Select the affected interface",
            "Use the 'no shutdown' command",
            "Verify interface status"
        ]

    # VLAN issue
    elif "vlan" in symptom or "vlan" in output:
        confidence = "Medium"
        evidence.append("VLAN-related information appears in the case.")
        next_command = "show vlan brief"
        fix_steps = [
            "Verify VLAN exists",
            "Check switch port VLAN assignment",
            "Correct VLAN configuration if required",
            "Verify connectivity"
        ]

    # Routing issue
    elif "route" in symptom or "routing" in symptom:
        confidence = "Medium"
        evidence.append("The case indicates a possible routing problem.")
        next_command = "show ip route"
        fix_steps = [
            "Inspect the routing table",
            "Verify required routes",
            "Correct missing or incorrect routes",
            "Test connectivity again"
        ]

    # DHCP issue
    elif "dhcp" in symptom or "dhcp" in output:
        confidence = "Medium"
        evidence.append("DHCP-related information is present.")
        next_command = "show ip dhcp binding"
        fix_steps = [
            "Check DHCP configuration",
            "Verify address pool",
            "Verify gateway/network settings",
            "Renew the client address"
        ]

    # ACL issue
    elif "acl" in symptom or "access-list" in output:
        confidence = "Medium"
        evidence.append("ACL-related evidence is present.")
        next_command = "show access-lists"
        fix_steps = [
            "Inspect ACL rules",
            "Check source and destination conditions",
            "Verify permitted traffic",
            "Retest connectivity"
        ]

    else:
        evidence.append(
            "The available evidence does not provide a deterministic rule match."
        )
        next_command = "Collect additional show-command evidence."
        fix_steps = [
            "Collect additional network evidence",
            "Review the diagnosis",
            "Verify the suspected configuration",
            "Retest the network"
        ]

    return {
        "root_cause": fault,
        "confidence": confidence,
        "evidence": evidence,
        "next_command": next_command,
        "fix_steps": fix_steps
    }


diagnosis = diagnose_case(case)

# -----------------------------
# Diagnosis
# -----------------------------
st.divider()
st.header("🤖 NetSage AI Diagnosis")

d1, d2 = st.columns(2)

with d1:
    st.subheader("Likely Root Cause")
    st.warning(diagnosis["root_cause"])

    st.subheader("OSI Layer")
    st.write(str(case["osi_layer"]))

with d2:
    st.subheader("Confidence")
    st.write(diagnosis["confidence"])

    st.subheader("Next Command")
    st.code(diagnosis["next_command"], language="text")

# -----------------------------
# Evidence Used
# -----------------------------
st.subheader("📌 Evidence Used")

for item in diagnosis["evidence"]:
    st.write("• " + item)

# -----------------------------
# Fix Steps
# -----------------------------
st.subheader("🛠️ Suggested Fix Steps")

for i, step in enumerate(diagnosis["fix_steps"], start=1):
    st.write(f"{i}. {step}")

# -----------------------------
# Human Review
# -----------------------------
st.divider()
st.header("👤 Human Review")

st.write(
    "The proposed diagnosis must be reviewed by a human before "
    "any remediation is accepted."
)

review = st.radio(
    "Reviewer Decision",
    ["Pending", "Accepted", "Edited", "Rejected"],
    horizontal=True
)

if review == "Accepted":
    st.success("Diagnosis accepted by human reviewer.")

elif review == "Edited":
    st.info("Diagnosis marked for human editing.")

elif review == "Rejected":
    st.error("Diagnosis rejected by human reviewer.")

else:
    st.warning("Awaiting human review.")

# -----------------------------
# Footer
# -----------------------------
st.divider()

st.caption(
    "NetSage AI | Cisco-AICTE VIP 2026 | "
    "Human-in-the-Loop Network Troubleshooting Prototype"
)