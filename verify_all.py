from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise SystemExit("Enable Python assertions to run the checks.")
root = Path(__file__).resolve().parent
checks = ['S1_Search/Replay/check_records.py',
          'S3_Appraisal/check_scope.py',
          'S3_Appraisal/rescreen.py',
          'S3_Appraisal/test_robustness.py',
          'S3_Appraisal/verify_arms.py',
          'S3_Appraisal/Extension/verify.py',
          'S4_Reconstruction/verify.py',
          'S7_Clinical/verify.py']
for check in checks:
    print(check, flush=True)
    subprocess.run([sys.executable, '-B', check], check=True, cwd=root)
print("All eight offline checks passed.")
