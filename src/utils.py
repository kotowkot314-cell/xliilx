import subprocess, os
from platform import PROFILE

def run(cmd, silent=False):
    o, p = PROFILE.os, PROFILE.priv
    try:
        if o == "android":
            if p == "root": r = subprocess.check_output(["su","-c",cmd],stderr=subprocess.STDOUT,timeout=30)
            elif p == "shizuku":
                r = subprocess.check_output(["/data/local/tmp/su","-c",cmd],stderr=subprocess.STDOUT,timeout=30) if os.path.exists("/data/local/tmp/su") else subprocess.check_output(["rish","-c",cmd],stderr=subprocess.STDOUT,timeout=30)
            else: r = subprocess.check_output(cmd,shell=True,stderr=subprocess.STDOUT,timeout=30)
        elif o == "linux_pc":
            r = subprocess.check_output(["sudo","-n","bash","-c",cmd],stderr=subprocess.STDOUT,timeout=30) if p=="root" else subprocess.check_output(cmd,shell=True,stderr=subprocess.STDOUT,timeout=30)
        elif o == "win_mac":
            r = subprocess.check_output(cmd,shell=True,stderr=subprocess.STDOUT,timeout=30)
        else:
            r = subprocess.check_output(cmd,shell=True,stderr=subprocess.STDOUT,timeout=30)
        if not silent: print(r.decode(errors="ignore"))
        return r
    except Exception as e:
        if not silent: print(f"[!] {e}")
        return b""

def can(feature):
    o, p = PROFILE.os, PROFILE.priv
    if feature == "capture": return o in ("linux_pc","android") and p in ("root","shizuku")
    if feature == "ir": return o == "android" and (p=="root" or os.path.exists("/dev/lirc0"))
    if feature == "sysfiles": return p in ("root","jailbreak","admin")
    if feature == "scan": return True
    if feature == "wordgen": return True
    if feature == "anonymize": return True
    return False