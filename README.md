#<----------------------------------------------- AMIRALLAH -------------------------------------------->
# 🛰️ Enc-Scan — Encrypted Network Scanner

A **next-generation encrypted network scanner** written in Python that encrypts every request, response, and payload end-to-end. Built for security researchers who want stealth, flexibility, and full control over their scan traffic.

> 🔐 Fully encrypted traffic · ⚡ Multi-threaded · 🎭 Decoy & spoof support · 🧩 Modular CLI

---

## 📖 Overview

**Enc-Scan** is a powerful Python-based scanning tool designed with **encryption-first** architecture. Unlike traditional scanners that send plaintext probes and leak signatures on the wire, Enc-Scan encrypts the entire communication channel — requests, payloads, and responses — making traffic analysis and signature-based detection significantly harder.

Whether you're doing **reconnaissance**, **authorized penetration testing**, or **CTF challenges**, Enc-Scan gives you fine-grained control over scan type, timing, threading, and traffic obfuscation.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔐 **End-to-End Encryption** | All requests, responses, and payloads are encrypted in transit |
| 🎭 **Decoy Scanning (`--decoy`)** | Spoof source IPs to mask the real scanner |
| 🕵️ **Spoofing (`--spoof`)** | Custom source headers and identifiers to evade fingerprinting |
| ⚡ **Multi-threading (`-t`)** | Control concurrency with configurable thread count |
| 🎯 **Scan Type (`-s`)** | Choose between different scan modes (TCP, SYN, UDP, stealth, etc.) |
| 🐢 **Delay Control (`-d`)** | Add delays between packets to reduce detection |
| 📌 **Port Selection (`-p`)** | Scan single ports, ranges, or lists |
| 📝 **Output (`-o`)** | Save results to file for later analysis |
| 🔍 **Verbose Mode (`-v`)** | Detailed real-time output of scan activity |
| ❓ **Help (`-h`)** | Full usage guide with examples |

---

## 🧰 Requirements

- **Python** 3.8+
- `pip` (for dependencies)
- Linux (recommended) — tested on Debian-based distributions

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Installation

```bash
# Clone the repository
git clone https://github.com/amirallah313/Enc-scan.git
cd Enc-scan

# Make executable (optional)
chmod +x scanner.py
```

---

## 🎯 Usage

```bash
Basic stealth scan:
```bash
python scanner.py example.com -p 1-1024 -s syn -d 0.2 -t 100
```

2. Full scan with decoys:
```bash
python scanner.py 192.168.1.1 -p 1-65535 -s syn,fin,xmas --decoy 192.168.1.2,192.168.1.3
```

3. UDP scan with spoofing:
```bash
python scanner.py target.org -p 53,123,161 -s udp --spoof 10.0.0.5
```

## Requirements:

```bash
pip install cryptography nmap scapy colorama dnspython

```

```

---

## 🧭 Options Reference

| Flag | Long Form | Description | Example |
|---|---|---|---|
| `-h` | `--help` | Show help message and exit | `python scanner.py -h` |
| `-p` | `--port` | Target port(s) — single, list, or range | `-p 80,443` / `-p 1-1000` |
| `-t` | `--threads` | Number of concurrent threads | `-t 30` |
| `-s` | `--scan-type` | Scan mode (e.g. `tcp`, `syn`, `udp`, `stealth`) | `-s stealth` |
| `-d` | `--delay` | Delay between requests (seconds) | `-d 0.5` |
| `-o` | `--output` | Save results to file | `-o results.txt` |
| `-v` | `--verbose` | Verbose output | `-v` |
| `--decoy` | — | Spoof source IPs with decoys | `--decoy 1.2.3.4,5.6.7.8` |
| `--spoof` | — | Spoof headers / identifiers | `--spoof "curl/8.0"` |

---

## 🔐 How Encryption Works

Enc-Scan wraps every request and response in an encrypted layer before transmission. This means:

- **No plaintext signatures** are sent over the wire
- **Payload contents** are protected from passive inspection
- **Traffic patterns** are harder to fingerprint with IDS/IPS rules
- **Responses** are decrypted locally after receipt

> ⚠️ Note: Encryption is applied to the scanner's own protocol layer — it does not bypass TLS/SSL on the target itself.

---

## 📸 Sample Output

```
$ python scanner.py 192.168.1.10 -p 1-100 -t 20 -v

[+] Enc-Scan v1.0 — Encrypted Network Scanner
[+] Target     : 192.168.1.10
[+] Ports      : 1-100
[+] Threads    : 20
[+] Scan Type  : tcp
[+] Encryption : ENABLED 🔐

[*] Scanning...
[+] Port 22/tcp   OPEN   (ssh)
[+] Port 80/tcp   OPEN   (http)
[+] Port 443/tcp  OPEN   (https)

[✓] Scan complete — 3 open ports found
```

---

## 🗂️ Project Structure

```
Enc-scan/
├── scanner.py          # Main entry point
└── README.md
```

---

## 🧪 Tested On

- ✅ Debian 11 / 12
- ✅ Ubuntu 20.04 / 22.04 / 24.04
- ✅ Kali Linux (rolling)

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repo
2. Create a branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -am 'Add awesome feature'`)
4. Push (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

Licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

---

## 📬 Contact & Community

- 👤 **Author:** [@amirallah313](https://github.com/amirallah313)
- 💬 **Telegram Channel:** [@Mrelite_APT](https://t.me/Mrelite_APT)
- 🐛 **Issues:** [Report a bug](https://github.com/amirallah313/Enc-scan/issues)

---

## ⭐ Support

If **Enc-Scan** helped you in your research or CTFs, drop a **star** ⭐ on the repo — it keeps the project alive!

---

<p align="center">
  <b>Built with 💙 by Amirallah — Enc-Scan</b><br>
  <i>Encrypt everything. Trust nothing.</i>
</p>
