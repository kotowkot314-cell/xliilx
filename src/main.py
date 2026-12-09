import sys
from platform import detect, ask, PROFILE
from utils import can

def banner():
    print(f"=== LINUxliilx ===\n{PROFILE.os} | {PROFILE.priv}")

def menu():
    print("1 scan\n2 capture\n3 ir\n4 wordgen\n5 crack\n6 anonymize\n0 exit")
    return input("> ").strip()

def main():
    detect()
    if input(f"[*] {PROFILE.os}/{PROFILE.priv} ok? y/n: ").lower() != "y": ask()
    while True:
        banner()
        c = menu()
        if c == "1":
            from scan import run_scan; run_scan()
        elif c == "2":
            if can("capture"): from capture import run_capture; run_capture()
            else: print("[!] no root/shizuku")
        elif c == "3":
            if can("ir"): from ir_remote import run_ir; run_ir()
            else: print("[!] no ir")
        elif c == "4":
            from wordgen import run_wordgen; run_wordgen()
        elif c == "5":
            from crack import run_crack; run_crack()
        elif c == "6":
            from anonymize import run_anonymize; run_anonymize()
        elif c == "0": sys.exit(0)

if __name__ == "__main__":
    main()