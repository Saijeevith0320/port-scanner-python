#!/usr/bin/env python3
import socket
import argparse
import csv

def scan_port(ip, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    try:
        result = sock.connect_ex((ip, port))
        if result == 0:
            return True
        return False
    except:
        return False
    finally:
        sock.close()

def scan_top_ports(ip, output_file):
    top_ports = [21,22,23,25,53,80,110,139,143,443,445,3306,3389,8080]
    open_ports = []

    print(f"Scanning {ip}...")

    for port in top_ports:
        if scan_port(ip, port):
            print(f"[OPEN] Port {port}")
            open_ports.append([ip, port, "OPEN"])
        else:
            print(f"[CLOSED] Port {port}")

    with open(output_file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["IP Address","Port","Status"])
        writer.writerows(open_ports)

    print(f"Scan complete. Report saved to {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple Python Port Scanner")
    parser.add_argument("--ip", required=True, help="Target IP address")
    parser.add_argument("--output", default="port_scan_report.csv", help="CSV output file")
    args = parser.parse_args()

    scan_top_ports(args.ip, args.output)
