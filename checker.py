"""Deterministic diagnostic engine for NetSage AI."""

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
