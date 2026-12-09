#!/bin/bash
DIR="${1:-.}"
for f in "$DIR"/*; do
  [ -f "$f" ] || continue
  N="anon_$(head -c 12 /dev/urandom | base64 | tr -dc 'a-zA-Z0-9' | head -c 12).dat"
  mv "$f" "$DIR/$N" && echo "[+] $(basename "$f") -> $N" || echo "[!] $f"
done