import subprocess
import datetime
import os
import sys

# ensure project root is on PYTHONPATH so tests can import 'app'
project_root = os.path.dirname(__file__)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

LOG_DIR = os.path.join(project_root, "logs")
LOG_FILE = os.path.join(LOG_DIR, "test_run.log")

if not os.path.isdir(LOG_DIR):
    os.makedirs(LOG_DIR)

# run pytest with updated environment
env = os.environ.copy()
env["PYTHONPATH"] = project_root + os.pathsep + env.get("PYTHONPATH", "")

result = subprocess.run(["pytest", "-q"], capture_output=True, text=True, env=env)

status = "PASSED" if result.returncode == 0 else "FAILED"

timestamp = datetime.datetime.now().isoformat()

with open(LOG_FILE, "a") as f:
    f.write(f"{timestamp} {status}\n")

print(result.stdout)
print(result.stderr)

# exit with pytest exit code so CI systems can react
exit(result.returncode)
