#            /______amirallah313_____\

#!/usr/bin/env python3

import socket
import ssl
import concurrent.futures
import ipaddress
import nmap
import argparse
import time
from datetime import datetime
from cryptography.fernet import Fernet
import json
import os
import random
from scapy.all import *
import dns.resolver
import signal
import sys
import logging
from colorama import init, Fore
from colorama import Fore, Style, init


def print_banner():
    banner = r"""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║    ███████╗███╗   ██╗ ██████╗    ███████╗ ██████╗ █████╗ ███╗   ██╗
║    ██╔════╝████╗  ██║██╔════╝    ██╔════╝██╔════╝██╔══██╗████╗  ██║
║    █████╗  ██╔██╗ ██║██║         ███████╗██║     ███████║██╔██╗ ██║
║    ██╔══╝  ██║╚██╗██║██║         ╚════██║██║     ██╔══██║██║╚██╗██║
║    ███████╗██║ ╚████║╚██████╗    ███████║╚██████╗██║  ██║██║ ╚████║
║    ╚══════╝╚═╝  ╚═══╝ ╚═════╝    ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝
║                                                              ║
║              🔐 Encrypted Network Scanner  v1.0.0            ║
║                  Author : amirallah313                       ║
║                  TG     : @Mrelite_APT                       ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)  # Initial setup


init(autoreset=True)
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


class AdvancedStealthPortScanner:
    def __init__(self):
        self.encryption_key = Fernet.generate_key()
        self.cipher_suite = Fernet(self.encryption_key)
        self.results = {}
        self.scan_id = datetime.now().strftime("%Y%m%d%H%M%S")
        self.config = self.load_config()
        self.packet_delay = 0.1  # Delay between packets for stealth
        self.decoys = []  # List of decoy IPs
        self.spoof_ip = None  # IP to spoof (for advanced stealth)

        signal.signal(signal.SIGINT, self.signal_handler)

    def load_config(self):
        """Load configuration from file"""
        default_config = {
            "timeout": 1.5,
            "max_threads": 200,
            "stealth_mode": True,
            "scan_types": {
                "tcp": True,
                "udp": False,
                "syn": True,
                "ack": False,
                "fin": False,
                "xmas": False,
                "null": False,
            },
            "ports": {
                "common": [
                    21,
                    22,
                    23,
                    25,
                    53,
                    80,
                    110,
                    143,
                    443,
                    465,
                    587,
                    993,
                    995,
                    3306,
                    3389,
                    5900,
                    8080,
                ],
                "range": "1-1024",
            },
            "output_formats": ["json", "txt"],
            "dns_resolution": True,
            "randomize_ports": True,
            "packet_delay": 0.1,
            "max_retries": 2,
        }

        try:
            with open("scanner_config.json", "r") as f:
                return json.load(f)
        except:
            return default_config

    def signal_handler(self, sig, frame):
        """Handle Ctrl+C signal"""
        print(Fore.RED + "\n[!] Received exit signal, saving results and exiting...")
        self.save_results()
        sys.exit(0)

    def encrypt_data(self, data):
        """Encrypt data"""
        if isinstance(data, str):
            data = data.encode()
        return self.cipher_suite.encrypt(data)

    def decrypt_data(self, encrypted_data):
        """Decrypt data"""
        return self.cipher_suite.decrypt(encrypted_data).decode()

    def save_results(self):
        """Save encrypted results"""
        if not self.results:
            return

        filename = f"scan_results_{self.scan_id}.enc"
        try:
            encrypted_data = self.encrypt_data(json.dumps(self.results))
            with open(filename, "wb") as f:
                f.write(encrypted_data)
            logger.info(
                Fore.GREEN + f"[+] Scan results saved to {filename} (encrypted)"
            )
        except Exception as e:
            logger.error(Fore.RED + f"[-] Error saving results: {str(e)}")

    def load_previous_results(self, filename):
        """Load previous scan results"""
        try:
            with open(filename, "rb") as f:
                encrypted_data = f.read()
            decrypted_data = self.decrypt_data(encrypted_data)
            return json.loads(decrypted_data)
        except Exception as e:
            logger.error(Fore.RED + f"[-] Error loading results: {str(e)}")
            return None

    def resolve_dns(self, host):
        """Resolve hostname to IP"""
        try:
            return socket.gethostbyname(host)
        except socket.gaierror:
            logger.error(Fore.RED + f"[-] DNS resolution failed for: {host}")
            return None

    def get_service_name(self, port, protocol="tcp"):
        """Get service name for port"""
        try:
            return socket.getservbyport(port, protocol)
        except:
            return "unknown"

    def tcp_scan(self, host, port):
        """Standard TCP scan"""
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(self.config["timeout"])
                result = s.connect_ex((host, port))
                if result == 0:
                    return True
            return False
        except Exception as e:
            logger.debug(f"TCP Scan error: {str(e)}")
            return False

    def stealth_syn_scan(self, host, port):
        """Advanced stealth SYN scan with evasion techniques"""
        try:
            # Randomize source port
            src_port = random.randint(1024, 65535)

            # Add random delay
            time.sleep(random.uniform(0, self.packet_delay))

            # Craft packet with random TTL and window size
            pkt = IP(dst=host, ttl=random.randint(64, 255)) / TCP(
                sport=src_port,
                dport=port,
                flags="S",
                window=random.randint(1024, 65535),
                seq=random.randint(0, 4294967295),
            )

            # Send packet with random padding
            send(pkt, verbose=0)

            # Listen for response with timeout
            sniff_timeout = self.config["timeout"]
            start_time = time.time()

            def packet_filter(p):
                return (
                    IP in p
                    and p[IP].src == host
                    and TCP in p
                    and p[TCP].dport == src_port
                    and (p[TCP].flags == 0x12 or p[TCP].flags == 0x14)
                )

            while time.time() - start_time < sniff_timeout:
                response = sniff(
                    filter=f"host {host} and tcp port {src_port}",
                    count=1,
                    timeout=sniff_timeout,
                    stop_filter=packet_filter,
                )

                if response:
                    if response[0][TCP].flags == 0x12:  # SYN-ACK
                        # Send RST to close connection
                        rst_pkt = IP(dst=host) / TCP(
                            sport=src_port,
                            dport=port,
                            flags="R",
                            seq=response[0][TCP].ack,
                        )
                        send(rst_pkt, verbose=0)
                        return True
                    elif response[0][TCP].flags == 0x14:  # RST-ACK
                        return False

            return False
        except Exception as e:
            logger.debug(f"Stealth SYN Scan error: {str(e)}")
            return False

    def udp_scan(self, host, port):
        """UDP scan with random payload"""
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
                s.settimeout(self.config["timeout"])

                # Send random payload
                payload = os.urandom(random.randint(8, 32))
                s.sendto(payload, (host, port))

                try:
                    data, addr = s.recvfrom(1024)
                    return True
                except socket.timeout:
                    # Check if port is possibly filtered
                    try:
                        s.connect((host, port))
                        return True
                    except:
                        return False
        except Exception as e:
            logger.debug(f"UDP Scan error: {str(e)}")
            return False

    def ssl_scan(self, host, port):
        """SSL/TLS certificate scan"""
        try:
            context = ssl.create_default_context()
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE

            with socket.create_connection(
                (host, port), timeout=self.config["timeout"]
            ) as sock:
                with context.wrap_socket(sock, server_hostname=host) as ssock:
                    cert = ssock.getpeercert()
                    cipher = ssock.cipher()
                    return {
                        "issuer": dict(x[0] for x in cert["issuer"]),
                        "subject": dict(x[0] for x in cert["subject"]),
                        "version": cert["version"],
                        "notBefore": cert["notBefore"],
                        "notAfter": cert["notAfter"],
                        "cipher": cipher[0] if cipher else None,
                        "tls_version": ssock.version(),
                    }
        except:
            return None

    def nmap_scan(self, host, ports):
        """Nmap scan for OS and service detection"""
        try:
            nm = nmap.PortScanner()
            # Use stealth timing template (T2)
            nm.scan(
                hosts=host,
                ports=ports,
                arguments="-sV -O -T2 --script=banner --max-retries 1",
            )
            return nm[host]
        except:
            return None

    def generate_random_user_agent(self):
        """Generate random User-Agent"""
        agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0.3 Safari/605.1.15",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0",
            "Mozilla/5.0 (Linux; Android 10; SM-G980F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.120 Mobile Safari/537.36",
        ]
        return random.choice(agents)

    def scan_port(self, host, port, scan_type="tcp"):
        """Scan a single port with specified method"""
        try:
            result = {
                "port": port,
                "protocol": "tcp",
                "status": "closed",
                "service": "unknown",
                "ssl": None,
                "banner": None,
                "scan_type": scan_type,
            }

            is_open = False
            retries = self.config["max_retries"]

            while retries > 0 and not is_open:
                if scan_type == "tcp":
                    is_open = self.tcp_scan(host, port)
                elif scan_type == "syn":
                    is_open = self.stealth_syn_scan(host, port)
                elif scan_type == "udp":
                    result["protocol"] = "udp"
                    is_open = self.udp_scan(host, port)
                elif scan_type == "fin":
                    is_open = self.fin_scan(host, port)
                elif scan_type == "xmas":
                    is_open = self.xmas_scan(host, port)
                elif scan_type == "null":
                    is_open = self.null_scan(host, port)

                retries -= 1
                if not is_open and retries > 0:
                    time.sleep(random.uniform(0.1, 0.5))

            if is_open:
                result["status"] = "open"
                result["service"] = self.get_service_name(port, result["protocol"])

                # Get additional info for open ports
                if port in [443, 465, 993, 995, 8443]:
                    ssl_info = self.ssl_scan(host, port)
                    if ssl_info:
                        result["ssl"] = ssl_info

                # Get service banner
                try:
                    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                        s.settimeout(2)
                        s.connect((host, port))
                        s.send(
                            b"HEAD / HTTP/1.1\r\nHost: example.com\r\nUser-Agent: "
                            + self.generate_random_user_agent().encode()
                            + b"\r\n\r\n"
                        )
                        banner = s.recv(1024).decode(errors="ignore").strip()
                        if banner:
                            result["banner"] = banner
                except:
                    pass

            return result
        except Exception as e:
            logger.error(Fore.RED + f"[-] Error scanning port {port}: {str(e)}")
            return None

    def parse_ports(self, ports_str):
        """Convert port string to list"""
        ports = set()
        parts = ports_str.split(",")

        for part in parts:
            if "-" in part:
                start, end = map(int, part.split("-"))
                ports.update(range(start, end + 1))
            else:
                ports.add(int(part))

        return (
            sorted(ports)
            if not self.config["randomize_ports"]
            else random.sample(sorted(ports), len(ports))
        )

    def scan_host(self, host, ports, scan_types=None):
        """Complete host scan"""
        if not scan_types:
            scan_types = [
                st for st, enabled in self.config["scan_types"].items() if enabled
            ]

        if self.config["dns_resolution"]:
            ip = self.resolve_dns(host)
            if not ip:
                return None
        else:
            ip = host

        self.results[host] = {
            "ip": ip,
            "scan_id": self.scan_id,
            "start_time": datetime.now().isoformat(),
            "ports": {},
        }

        logger.info(Fore.YELLOW + f"[*] Scanning host {host} ({ip})")

        # Nmap scan for OS detection
        if "tcp" in scan_types:
            nmap_result = self.nmap_scan(ip, ",".join(map(str, ports)))
            if nmap_result:
                self.results[host]["os"] = nmap_result.get("osmatch", [{}])[0].get(
                    "name", "unknown"
                )
                self.results[host]["hostname"] = nmap_result.get("hostnames", [{}])[
                    0
                ].get("name", "unknown")

        # Port scanning with different methods
        with concurrent.futures.ThreadPoolExecutor(
            max_workers=self.config["max_threads"]
        ) as executor:
            futures = []
            for port in ports:
                for scan_type in scan_types:
                    futures.append(executor.submit(self.scan_port, ip, port, scan_type))

            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result and result["status"] == "open":
                    if result["port"] not in self.results[host]["ports"]:
                        self.results[host]["ports"][result["port"]] = result
                    else:
                        # Merge results from different scan types
                        existing = self.results[host]["ports"][result["port"]]
                        if result.get("ssl"):
                            existing["ssl"] = result["ssl"]
                        if result.get("banner"):
                            existing["banner"] = result["banner"]

        self.results[host]["end_time"] = datetime.now().isoformat()
        self.results[host]["duration"] = str(
            datetime.fromisoformat(self.results[host]["end_time"])
            - datetime.fromisoformat(self.results[host]["start_time"])
        )

        logger.info(Fore.GREEN + f"[+] Scan completed for host {host}")
        return self.results[host]

    def print_results(self, host):
        """Display scan results"""
        if host not in self.results:
            logger.error(Fore.RED + f"[-] No results found for host {host}")
            return

        data = self.results[host]
        print(Fore.CYAN + f"\nScan results for {host} ({data['ip']})")
        print(Fore.CYAN + "=" * 60)
        print(f"Scan ID: {data['scan_id']}")
        print(f"Start time: {data['start_time']}")
        print(f"End time: {data['end_time']}")
        print(f"Duration: {data['duration']}")

        if "os" in data:
            print(f"\nProbable OS: {data['os']}")
        if "hostname" in data:
            print(f"Hostname: {data['hostname']}")

        print(Fore.YELLOW + "\nOpen ports:")
        print(Fore.YELLOW + "-" * 60)
        print(
            f"{'Port':<10}{'Protocol':<12}{'Service':<20}{'SSL Status':<15}{'Banner'}"
        )
        print("-" * 60)

        for port, info in sorted(data["ports"].items()):
            ssl_status = (
                Fore.GREEN + "Enabled" if info.get("ssl") else Fore.RED + "Disabled"
            )
            banner = info.get("banner", "")[:50] + "..." if info.get("banner") else ""
            print(
                f"{Fore.WHITE}{port:<10}{info['protocol']:<12}{info['service']:<20}{
                    ssl_status:<15}{Fore.CYAN}{banner}"
            )

        print(Fore.CYAN + "=" * 60)

    def run(self):
        """Main scanner execution"""
        parser = argparse.ArgumentParser(
            description="Advanced Stealth Port Scanner with Encryption"
        )
        parser.add_argument("host", help="Target host or IP address")
        parser.add_argument(
            "-p", "--ports", help="Ports to scan (e.g., 80,443 or 1-1000)", default=None
        )
        parser.add_argument(
            "-t", "--threads", type=int, help="Number of threads", default=None
        )
        parser.add_argument(
            "-s",
            "--scan-type",
            help="Scan type (tcp,syn,udp,fin,xmas,null)",
            default=None,
        )
        parser.add_argument(
            "-d", "--delay", type=float, help="Packet delay (seconds)", default=None
        )
        parser.add_argument(
            "-o", "--output", help="Save results to file", action="store_true"
        )
        parser.add_argument(
            "-v", "--verbose", help="Verbose output", action="store_true"
        )
        parser.add_argument("--decoy", help="Decoy IP addresses (comma separated)")
        parser.add_argument("--spoof", help="IP address to spoof")

        args = parser.parse_args()

        if args.verbose:
            logger.setLevel(logging.DEBUG)

        if args.threads:
            self.config["max_threads"] = args.threads

        if args.delay:
            self.packet_delay = args.delay

        if args.scan_type:
            for st in self.config["scan_types"]:
                self.config["scan_types"][st] = st in args.scan_type.split(",")

        if args.decoy:
            self.decoys = args.decoy.split(",")

        if args.spoof:
            self.spoof_ip = args.spoof

        ports = self.config["ports"]["common"]
        if args.ports:
            ports = self.parse_ports(args.ports)
        elif self.config["ports"]["range"]:
            ports = self.parse_ports(self.config["ports"]["range"])

        result = self.scan_host(args.host, ports)
        if result:
            self.print_results(args.host)
            if args.output:
                self.save_results()


if __name__ == "__main__":
    scanner = AdvancedStealthPortScanner()
    scanner.run()
    scanner.run()
    scanner.run()
