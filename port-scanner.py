import socket
import threading

TIMEOUT = 1

def tcp_scan(target, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(TIMEOUT)
            result = s.connect_ex((target, port))
            if result == 0:
                print(f"[TCP] Port{port} is OPEN")
    except Exception:
        pass

def udp_scan(target, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
         s.settimeout(TIMEOUT)
         s.sendto(b'', (target, port))
        try:
            data, _ = s.recvform(1024)
            print(f"[UDP] port{port} is OPEN or filtererd(respnded)")
        except socket.timeout:
            print(f"[UDP] port{port} is CLOSED or filtererd(NO RESPONSE)")

    except Exception:
            pass

def scan(target,ports, protocol = 'tcp'):
    threads = []
    for port in ports:
        if protocol.lower() == 'tcp':
            t = threading.Thread(target=tcp_scan, args=(target, port))
        elif protocol.lower() == 'udp':
            t = threading.Thread(target= udp_scan, args=(target, port))
        else:
            print("Invalid protocol! USE tcp or udp")
            return
        threads.append(t)
        t.start()
    for t in threads:
        t.join()

if __name__ == "__main__":
    target = input("Enter target IP or hostname:").strip()
    port_range = input("Enter port range (e.g. , 20 -100): ").strip()
    protocol = input("Enter protocol (tcp/udp): ").strip().lower()

    start_port, end_port = map(int, port_range.split('-'))
    ports = range(start_port, end_port + 1 )

    scan(target, ports, protocol)
    print("Scan completed.")