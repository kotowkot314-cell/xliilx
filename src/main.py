import sys
from platform import detect, ask, PROFILE
from utils import can

def banner():
    print("\n" + "=" * 40)
    print("         LINUxliilx v1.0")
    print(f"  OS: {PROFILE.os} | PRIV: {PROFILE.priv}")
    print("=" * 40)

def menu():
    print("\n1. scan        — сканирование портов/подсетей")
    print("2. capture     — захват трафика")
    print("3. ir_remote   — ИК-пульт")
    print("4. wordgen     — генерация словаря")
    print("5. crack       — проверка хэшей")
    print("6. anonymize   — анонимизация файлов")
    print("0. exit")
    return input("> ").strip()

def confirm_profile():
    detect()
    print(f"[*] Определено: {PROFILE.os} / {PROFILE.priv}")
    if input("Подтвердить? (y/n): ").strip().lower() != "y":
        ask()
    banner()

def main():
    confirm_profile()

    while True:
        c = menu()

        if c == "1":
            try:
                from scan import run_scan
                run_scan()
            except Exception as e:
                print(f"[!] scan: {e}")

        elif c == "2":
            if can("capture"):
                try:
                    from capture import run_capture
                    run_capture()
                except Exception as e:
                    print(f"[!] capture: {e}")
            else:
                print("[!] capture недоступен: нужен root/shizuku/sudo")

        elif c == "3":
            if can("ir"):
                try:
                    from ir_remote import run_ir
                    run_ir()
                except Exception as e:
                    print(f"[!] ir: {e}")
            else:
                print("[!] ИК недоступен на этом устройстве")

        elif c == "4":
            try:
                from wordgen import run_wordgen
                run_wordgen()
            except Exception as e:
                print(f"[!] wordgen: {e}")

        elif c == "5":
            try:
                from crack import run_crack
                run_crack()
            except Exception as e:
                print(f"[!] crack: {e}")

        elif c == "6":
            try:
                from anonymize import run_anonymize
                run_anonymize()
            except Exception as e:
                print(f"[!] anonymize: {e}")

        elif c == "0":
            print("Выход.")
            sys.exit(0)

        else:
            print("[!] Неверный пункт меню")

if __name__ == "__main__":
    main()