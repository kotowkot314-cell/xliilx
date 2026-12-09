import os, random, string

def run_anonymize():
    d = input("dir (.): ").strip() or "."
    for f in os.listdir(d):
        p = os.path.join(d,f)
        if os.path.isfile(p):
            n = "anon_"+''.join(random.choices(string.ascii_letters+string.digits,k=12))+".dat"
            try:
                os.rename(p, os.path.join(d,n)); print(f"[+] {f} -> {n}")
            except Exception as e: print(f"[!] {f}: {e}")