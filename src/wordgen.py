def run_wordgen():
    b = input("base: ").strip()
    n = int(input("n: ") or 100)
    with open("wordlist.txt","w") as f:
        for i in range(n): f.write(f"{b}{i}\n")
    print(f"[+] wordlist.txt {n}")