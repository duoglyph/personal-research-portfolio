"""Clean, render and validate the public website. No third-party Python packages."""
import os, shutil, subprocess, sys
from pathlib import Path
root = Path(__file__).resolve().parents[1]
os.chdir(root)
# A clean build prevents an old published draft from lingering in the output.
shutil.rmtree('_site', ignore_errors=True)
quarto = os.environ.get('QUARTO_BIN', 'quarto')
subprocess.run([quarto, 'render'], check=True)
subprocess.run([sys.executable, 'scripts/validate.py'], check=True)

subprocess.run([sys.executable, "scripts/privacy_check.py"], check=True)
