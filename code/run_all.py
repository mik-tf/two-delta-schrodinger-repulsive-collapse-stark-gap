"""Run all Python verification scripts in order (no scipy required)."""
import subprocess
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parent

for script in ("check_asymptotics.py", "check_witnesses.py", "test_sabotage.py"):
    print(f"=== Running {script} ===")
    subprocess.run([sys.executable, str(CODE / script)], check=True)

print("ALL PASS")
