SOC2_CONTROLS = [
    "Access control policies are documented and enforced",
    "Multi-factor authentication is required for all users",
    "Data encryption at rest is implemented",
    "Data encryption in transit is implemented",
    "Incident response procedures are documented",
    "Security awareness training is provided annually",
    "Vulnerability management program exists",
    "Change management procedures are documented",
    "Backup and recovery procedures are tested",
    "Vendor risk management program exists",
]

HIPAA_CONTROLS = [
    "PHI access is limited to authorized personnel only",
    "Audit logs for PHI access are maintained",
    "PHI is encrypted at rest and in transit",
    "Business Associate Agreements are in place",
    "Employee HIPAA training is documented annually",
    "Risk analysis has been conducted and documented",
    "Data breach notification procedures exist",
    "PHI disposal procedures are documented",
    "Minimum necessary PHI access policy exists",
    "Physical safeguards for PHI systems are in place",
]

FRAMEWORKS = {
    "SOC2": SOC2_CONTROLS,
    "HIPAA": HIPAA_CONTROLS
}
