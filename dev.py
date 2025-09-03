import socket

def port_scanner(target):
    print(f"\nScanning target: {target}\n")
    for port in range(1, 1025):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)  # 1 second timeout
            result = sock.connect_ex((target, port))  # 0 means open
            if result == 0:
                print(f"Port {port} is OPEN")
            sock.close()
        except:
            pass

if __name__ == "__main__":
    target = input("Enter target host/IP: ")
    port_scanner(target)
