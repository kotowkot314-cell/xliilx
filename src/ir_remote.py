import os
from utils import run, can
from platform import PROFILE

def run_ir():
    if not can("ir"): print("[!] no ir"); return
    c = input("hex: ").strip()
    if os.path.exists("/dev/lirc0"):
        run(f"echo '{c}' > /dev/lirc0")
    else:
        run(f"am broadcast -a android.intent.action.IR --es code {c}")