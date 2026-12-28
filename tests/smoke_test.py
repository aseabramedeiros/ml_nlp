"""Run default notebook Python cells in independent processes, without Jupyter."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
files = sorted((ROOT / "notebooks").rglob("*.ipynb"))
failed = []
for path in files:
    n = json.loads(path.read_text(encoding="utf-8"))
    assert n["nbformat"] == 4
    snippets = []
    for i, cell in enumerate(n["cells"]):
        if cell["cell_type"] == "code":
            source = "".join(cell["source"])
            compile(source, f"{path.name}:cell-{i}", "exec")
            snippets.append(source)
    env = {k:v for k,v in os.environ.items() if not k.startswith("ML_NLP_")}
    env.update(MPLBACKEND="Agg", PYTHONWARNINGS="ignore:FigureCanvasAgg is non-interactive")
    start = time.monotonic()
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp) / "run.py"
        script.write_text("\n\n".join(snippets) + "\n", encoding="utf-8")
        proc = subprocess.run([sys.executable, str(script)], cwd=ROOT, env=env,
                              capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    print(f"{'PASS' if proc.returncode == 0 else 'FAIL'} {path.relative_to(ROOT)} ({time.monotonic()-start:.2f}s)")
    if proc.returncode:
        failed.append(path)
        print(proc.stdout)
        print(proc.stderr)
print(f"{len(files)-len(failed)}/{len(files)} notebooks passed")
sys.exit(bool(failed))
