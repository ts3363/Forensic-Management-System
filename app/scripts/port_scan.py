import socket

def scan_ports():
    ports = [3306, 3307, 3308, 80, 443, 8080]
    for port in ports:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            result = s.connect_ex(('127.0.0.1', port))
            if result == 0:
                print(f"Port {port} is OPEN")
            else:
                print(f"Port {port} is CLOSED")

if __name__ == "__main__":
    scan_ports()
