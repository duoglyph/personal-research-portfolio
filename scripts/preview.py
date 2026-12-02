"""Local-only main preview plus optional isolated examples; never publishes."""
from pathlib import Path
import subprocess
root=Path(__file__).resolve().parents[1]
examples=root.parent/'local-examples'
process=None
try:
    if examples.is_dir():
        process=subprocess.Popen(['quarto','preview','--render','html','--host','127.0.0.1','--port','8768','--no-browser'],cwd=examples)
    subprocess.run(['quarto','preview','--profile','preview','--render','html','--host','127.0.0.1','--port','8766','--no-browser'],cwd=root,check=True)
finally:
    if process is not None:
        process.terminate()
