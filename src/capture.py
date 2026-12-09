from utils import run, can

def run_capture():
    if not can("capture"): print("[!] no"); return
    i = input("iface (any): ").strip() or "any"
    run(f"tcpdump -i {i} -c 20 -nn")