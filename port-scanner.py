import socket
import threading
import sys

print_lock = threading.Lock()

def scan_port(ip, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        conn = s.connect_ex((ip, port))
        if conn == 0:
            with print_lock:
                print(f"[+] Port {port} is open")
        s.close()
    except:
        pass

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 port_scanner.py <ip>")
        return

    target_ip = sys.argv[1]
    print(f"Scanning target: {target_ip}")

    threads = []

    for port in range(20, 1025):
        t = threading.Thread(target=scan_port, args=(target_ip, port))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("Scan completed.")

if __name__ == "__main__":
    main()
