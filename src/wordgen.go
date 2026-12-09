package main

import (
    "bufio"
    "fmt"
    "os"
    "strconv"
)

func main() {
    if len(os.Args) < 3 { fmt.Println("usage: wordgen <base> <n>"); return }
    base := os.Args[1]
    n, _ := strconv.Atoi(os.Args[2])
    f, _ := os.Create("wordlist.txt")
    defer f.Close()
    w := bufio.NewWriter(f)
    defer w.Flush()
    for i := 0; i < n; i++ { fmt.Fprintf(w, "%s%d\n", base, i) }
    fmt.Printf("[+] wordlist.txt %d\n", n)
}