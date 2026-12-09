import os, sys, platform, subprocess

class P:
    os = None
    priv = None

PROFILE = P()

def _priv():
    try:
        if os.name == "nt":
            return "admin" if subprocess.run(["net","session"],capture_output=True).returncode==0 else "none"
        out = subprocess.check_output(["id"],timeout=2).decode()
        if "uid=0" in out: return "root"
    except: pass
    if os.path.exists("/data/local/tmp/su") or os.path.exists("/system/bin/su"):
        try:
            if "uid=0" in subprocess.check_output(["su","-c","id"],timeout=2).decode(): return "root"
        except: pass
        return "shizuku"
    if os.path.exists("/data/local/tmp/shizuku"): return "shizuku"
    if os.path.exists("/bin/bash") and os.path.exists("/usr/sbin/sshd") and platform.system().lower()=="darwin": return "jailbreak"
    if os.path.exists("/usr/bin/apt") and "iSH" in platform.platform(): return "ish_shell"
    return "none"

def detect():
    s = platform.system().lower()
    if "android" in s or "termux" in os.environ.get("PREFIX",""):
        PROFILE.os = "android"
    elif "linux" in s:
        PROFILE.os = "linux_pc"
    elif "darwin" in s:
        PROFILE.os = "ios" if os.path.exists("/var/mobile") or "iPhone" in platform.platform() else "win_mac"
    elif "windows" in s:
        PROFILE.os = "win_mac"
    else:
        PROFILE.os = "unknown"
    PROFILE.priv = _priv()

def ask():
    detect()
    print(f"[*] {PROFILE.os} / {PROFILE.priv}")
    if input("ok? y/n: ").strip().lower() != "y":
        PROFILE.os = input("os (android/ios/linux_pc/win_mac): ").strip()
        PROFILE.priv = input("priv (root/shizuku/jailbreak/ish_shell/none/admin): ").strip()
    return PROFILE

if __name__ == "__main__":
    detect(); print(PROFILE.os, PROFILE.priv)