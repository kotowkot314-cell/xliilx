import socket
from platform import PROFILE
from utils import run

def run_scan():
    t = input("ip: ").strip()
    if "/" in t:
        if PROFILE.priv in ("root","shizuku") and PROFILE.os in ("android","linux_pc"):
            run(f"nmap -sn {t}")
        else:
            print("[!] need root for subnet")
        return
    for p in [21,22,23,25,53,80,110,143,443,445,3306,3389,8080,8443]:
        s = socket.socket(); s.settimeout(0.5)
        try:
            if s.connect_ex((t,p))==0: print(f"[+] {p}")
        except: pass
        finally: s.close()