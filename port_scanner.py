import socket

def scan_port(target, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    result = s.connect_ex((target, port))
    s.close()
    return result == 0

def port_scanner(target, start_port, end_port):
    print(f"\nScanning {target} from port {start_port} to {end_port}\n")

    for port in range(start_port, end_port + 1):
        if scan_port(target, port):
            print(f"[+] Port {port} is OPEN")

if __name__ == "__main__":
    target = input("Enter target IP or domain: ")
    start = int(input("Start port: "))
    end = int(input("End port: "))

    port_scanner(target, start, end)
