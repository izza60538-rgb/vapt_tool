import socket

def scan_ports(target):
    print(f"\nScanning Target: {target}\n")
    open_ports = []

    for port in range(20, 1025):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        result = s.connect_ex((target, port))
        if result == 0:
            print(f"Port {port} is OPEN")
            open_ports.append(port)

            # Try to get service banner
            try:
                banner = s.recv(1024).decode().strip()
                print("Service Info:", banner)
            except:
                print("No banner available")

        s.close()

    return open_ports


def vulnerability_analysis(open_ports):
    print("\n--- Vulnerability Analysis ---\n")

    for port in open_ports:
        if port == 21:
            print("⚠ FTP (21) - Possible anonymous login risk")
        elif port == 22:
            print("⚠ SSH (22) - Possible brute-force risk")
        elif port == 23:
            print("⚠ Telnet (23) - Insecure protocol")
        elif port == 80:
            print("⚠ HTTP (80) - Check web vulnerabilities")
        elif port == 443:
            print("✔ HTTPS (443) - Secure communication")

    print("\nScan Completed.")


# Run program
target = input("Enter IP or Domain: ")
ports = scan_ports(target)
vulnerability_analysis(ports)