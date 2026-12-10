use std::env;
use std::fs::File;
use std::io::{BufRead, BufReader};
use md5::{Md5, Digest};
use sha1::Sha1;
use sha2::Sha256;

fn hex(bytes: &[u8]) -> String {
    bytes.iter().map(|b| format!("{:02x}", b)).collect()
}

fn detect_type(h: &str) -> Option<&'static str> {
    match h.len() {
        32 => Some("md5"),
        40 => Some("sha1"),
        64 => Some("sha256"),
        _  => None,
    }
}

fn check(word: &str, target: &str, kind: &str) -> bool {
    match kind {
        "md5"    => hex(&Md5::digest(word.as_bytes())) == target,
        "sha1"   => hex(&Sha1::digest(word.as_bytes())) == target,
        "sha256" => hex(&Sha256::digest(word.as_bytes())) == target,
        _        => false,
    }
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() < 3 {
        eprintln!("usage: crack <hash> <wordlist>");
        std::process::exit(1);
    }

    let target = args[1].to_lowercase();
    let kind = match detect_type(&target) {
        Some(k) => k,
        None => {
            eprintln!("[!] неизвестный тип хэша (длина {})", target.len());
            std::process::exit(1);
        }
    };

    println!("[*] тип: {}, словарь: {}", kind, args[2]);

    let file = match File::open(&args[2]) {
        Ok(f) => f,
        Err(e) => {
            eprintln!("[!] не удалось открыть словарь: {}", e);
            std::process::exit(1);
        }
    };

    let reader = BufReader::new(file);
    for (i, line) in reader.lines().enumerate() {
        let word = match line {
            Ok(w) => w.trim_end_matches(&['\r', '\n'][..]).to_string(),
            Err(_) => continue,
        };
        if word.is_empty() {
            continue;
        }
        if check(&word, &target, kind) {
            println!("[+] найдено: '{}' (строка {})", word, i + 1);
            return;
        }
    }

    println!("[-] не найдено");
}