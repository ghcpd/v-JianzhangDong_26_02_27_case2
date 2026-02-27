import os
from datetime import datetime
from pathlib import Path


def pytest_sessionfinish(session, exitstatus):
    status = "PASSED" if exitstatus == 0 else "FAILED"
    log_dir = Path(__file__).resolve().parent.parent / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_path = log_dir / "test_run.log"
    timestamp = datetime.utcnow().isoformat() + "Z"
    with log_path.open("a", encoding="utf-8") as f:
        f.write(f"{timestamp} - {status}\n")
