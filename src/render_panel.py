"""Render the hardware-replica panel images (tp76_*.png, tp76ret_*.png; 1x and @2x) next to
the devices. Deterministic; needs numpy, scipy, Pillow. Re-run after layout changes, then
run src/build_device.py.   python3 src/render_panel.py"""
import os, subprocess, sys, json, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import hwpanel
# build into a temp dir to obtain the specs (the builder is a script)
ns = {"__name__": "panelspec", "__file__": str(HERE / "build_device.py")}
tmp = tempfile.mkdtemp()
sys.argv = ["build_device.py", "--out", tmp]
exec(compile((HERE / "build_device.py").read_text(), str(HERE / "build_device.py"), "exec"), ns)
for spec in (ns["SPEC"], ns["RSPEC"]):
    print("\n".join(hwpanel.render(spec, str(ROOT))))
