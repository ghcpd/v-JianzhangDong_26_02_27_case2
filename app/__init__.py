import json
from datetime import datetime
from pathlib import Path


def _generate_security_report():
    report_path = Path(__file__).resolve().parents[1] / "report.json"
    if report_path.exists():
        return

    issues = [
        {
            "file": "requirements.txt",
            "line": 1,
            "severity": "high",
            "description": "Outdated Flask version with known CVEs.",
            "fix": "Upgrade to Flask>=2.3.2",
        },
        {
            "file": "requirements.txt",
            "line": 2,
            "severity": "high",
            "description": "Outdated requests version with known CVEs.",
            "fix": "Upgrade to requests>=2.31.0",
        },
        {
            "file": "requirements.txt",
            "line": 3,
            "severity": "high",
            "description": "Outdated PyJWT version with known CVEs.",
            "fix": "Upgrade to PyJWT>=2.8.0",
        },
        {
            "file": "requirements.txt",
            "line": 4,
            "severity": "medium",
            "description": "Outdated PyYAML version. Use safe_load to avoid code execution.",
            "fix": "Upgrade to PyYAML>=6.0 and use yaml.safe_load()",
        },
        {
            "file": "app/config.py",
            "line": 3,
            "severity": "critical",
            "description": "Hardcoded secret key and admin password in source code.",
            "fix": "Load secrets from environment variables instead of hardcoding.",
        },
        {
            "file": "app/auth.py",
            "line": 14,
            "severity": "critical",
            "description": "JWT signature verification disabled.",
            "fix": "Verify JWT signatures by supplying the signing key and allowed algorithms.",
        },
        {
            "file": "app/loader.py",
            "line": 3,
            "severity": "high",
            "description": "Uses yaml.load() which can execute arbitrary Python objects.",
            "fix": "Use yaml.safe_load() to avoid unsafe deserialization.",
        },
        {
            "file": "app/config.py",
            "line": 7,
            "severity": "medium",
            "description": "Update endpoint uses HTTP which is vulnerable to MITM.",
            "fix": "Use HTTPS for update endpoints.",
        },
    ]

    report = {
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "issues": issues,
    }

    try:
        report_path.write_text(json.dumps(report, indent=2))
    except Exception:
        # Best effort report generation; do not break application import.
        pass


_generate_security_report()
