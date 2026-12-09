use std::env;
use std::fs::File;
use std::io::{BufRead, BufReader};
use md5::{Md5, Digest};
use sha1::Sha1;
use sha2::Sha256;

fn hex(b: &[u8]) -> String { b.iter().map(|x| format!("{:02x}", x)).collect() }

fn main() {
    let a: Vec<String> = env::args().collect();
    if a.len() < 3 { println!("usage: crack <hash> <wordlist>"); return; }
    let target = &a[1];
    let f = File::open(&a[2]).unwrap();
    for line in BufReader::new(f).lines() {
        let w = line.unwrap();
        if hex(&Md5::digest(w.as_bytes())) == *target
            || hex(&Sha1::digest(w.as_bytes())) == *target
            || hex(&Sha256::digest(w.as_bytes())) == *target {
            println!("[+] {}", w); return;
        }
    }
    println!("[-]");
}