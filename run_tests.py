#!/usr/bin/env python3
import os
import sys
import subprocess
from datetime import datetime

# Set environment variables for tests
os.environ["SECRET_KEY"] = "secure-key"
os.environ["ADMIN_PASSWORD"] = "admin-password"
os.environ["PYTHONPATH"] = "."

# Log file setup
log_file = "logs/test_run.log"
os.makedirs("logs", exist_ok=True)

# Run pytest and capture output
with open(log_file, "w") as f:
    f.write(f"Test Run Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    f.write("=" * 80 + "\n\n")
    
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/", "-v", "--tb=short"],
        capture_output=True,
        text=True
    )
    
    f.write(result.stdout)
    if result.stderr:
        f.write("\nSTDERR:\n")
        f.write(result.stderr)
    
    f.write("\n" + "=" * 80 + "\n")
    if result.returncode == 0:
        f.write("Status: PASSED\n")
    else:
        f.write("Status: FAILED\n")
    f.write(f"Test Run Ended: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

# Print summary
print(f"Test results saved to {log_file}")
sys.exit(result.returncode)
