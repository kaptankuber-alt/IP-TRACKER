import argparse
import json
import sys
from kuber_ip import __version__
from kuber_ip import core
from kuber_ip.reports import save_json, save_csv

BANNER = r"""
╦╔═╦ ╦╔╗╔╔═╗╦═╗
╠╩╗║ ║║║║╠═╣╠╦╝
╩ ╩╚═╝╝╚╝╩ ╩╩╚═
       IP INTELLIGENCE X
  Defensive OSINT • Network Diagnostics
"""

def show(data):
    print(json.dumps(data, indent=2, ensure_ascii=False))

def interactive():
    while True:
        print(BANNER)
        print("[1] Discover my public IP")
        print("[2] Analyze public/private IP")
        print("[3] Domain resolution")
        print("[4] DNS records (optional dnspython)")
        print("[5] Ping diagnostics")
        print("[6] Traceroute diagnostics")
        print("[7] Exit")
        choice = input("\nKUBER-X > ").strip()
        try:
            if choice == "1":
                show(core.public_ip())
            elif choice == "2":
                show(core.analyze_ip(input("IP address: ").strip()))
            elif choice == "3":
                host = input("Domain: ").strip()
                result = core.resolve_domain(host)
                result["reverse_dns"] = [core.reverse_dns(ip) for ip in result["addresses"]]
                show(result)
            elif choice == "4":
                show(core.dns_records(input("Domain: ").strip()))
            elif choice == "5":
                show(core.ping(input("Host/IP: ").strip()))
            elif choice == "6":
                show(core.traceroute(input("Host/IP: ").strip()))
            elif choice == "7":
                print("Stay ethical. Goodbye.")
                return
            else:
                print("Choose a valid menu option.")
        except (ValueError, RuntimeError, OSError, Exception) as exc:
            print(f"[!] {exc}")
        input("\nPress Enter to continue...")

def main():
    parser = argparse.ArgumentParser(description="KUBER IP INTELLIGENCE X — defensive network intelligence")
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="command")
    mine = sub.add_parser("my-ip", help="Discover your public IP")
    mine.add_argument("--json", dest="json_path")
    mine.add_argument("--csv", dest="csv_path")
    p = sub.add_parser("ip", help="Analyze an IP address")
    p.add_argument("address")
    p.add_argument("--json", dest="json_path")
    p.add_argument("--csv", dest="csv_path")
    d = sub.add_parser("domain", help="Resolve a domain")
    d.add_argument("hostname")
    d.add_argument("--json", dest="json_path")
    d.add_argument("--csv", dest="csv_path")
    dns = sub.add_parser("dns", help="Query DNS records (requires dnspython)")
    dns.add_argument("hostname")
    dns.add_argument("--json", dest="json_path")
    dns.add_argument("--csv", dest="csv_path")
    r = sub.add_parser("rdap", help="Look up public IP allocation")
    r.add_argument("address")
    r.add_argument("--json", dest="json_path")
    r.add_argument("--csv", dest="csv_path")
    pi = sub.add_parser("ping", help="Ping a host")
    pi.add_argument("target")
    pi.add_argument("--json", dest="json_path")
    pi.add_argument("--csv", dest="csv_path")
    tr = sub.add_parser("trace", help="Traceroute a host")
    tr.add_argument("target")
    tr.add_argument("--json", dest="json_path")
    tr.add_argument("--csv", dest="csv_path")
    args = parser.parse_args()

    if not args.command:
        interactive()
        return
    try:
        if args.command == "my-ip":
            result = core.public_ip()
        elif args.command == "ip":
            result = core.analyze_ip(args.address)
        elif args.command == "domain":
            result = core.resolve_domain(args.hostname)
            result["reverse_dns"] = [core.reverse_dns(ip) for ip in result["addresses"]]
        elif args.command == "dns":
            result = core.dns_records(args.hostname)
        elif args.command == "rdap":
            result = core.rdap_lookup(args.address)
        elif args.command == "ping":
            result = core.ping(args.target)
        elif args.command == "trace":
            result = core.traceroute(args.target)
        show(result)
        if args.json_path:
            print("[+] JSON report:", save_json(result, args.json_path))
        if args.csv_path:
            print("[+] CSV report:", save_csv(result, args.csv_path))
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
