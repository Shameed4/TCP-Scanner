import argparse
from scapy.all import *
import socket
import ssl
import traceback

def syn_scan(ip: str, port: int):
    syn_packet = IP(dst=ip) / TCP(dport=port, flags="S")
    response = sr1(syn_packet, timeout=3, verbose=0)
    return response and response.haslayer(TCP) and response.getlayer(TCP).flags == 0x12


def get_port_type(ip, port):
    context = ssl.create_default_context()
    context.check_hostname = False
    
    def try_receive(s):
        try:
            return s.recv(1024).decode(errors="ignore")
        except (socket.timeout, ConnectionResetError):
            return None
    
    try:
        # Case 2
        with socket.create_connection((ip, port), timeout=3) as s:
            try:
                with context.wrap_socket(s, server_hostname=ip) as ssl_sock:
                    response = try_receive(ssl_sock)
                    if response:
                        return "(2) TLS server-initiated", response
            except (ssl.SSLError, TimeoutError):
                pass

        # Case 1
        with socket.create_connection((ip, port), timeout=3) as s:
            response = try_receive(s)
            if response:
                return "(1) TCP server-initiated", response

        # Case 4
        with socket.create_connection((ip, port), timeout=3) as s:
            try:
                with context.wrap_socket(s, server_hostname=ip) as ssl_sock:
                    ssl_sock.send(b'GET / HTTP/1.0\r\n\r\n')
                    response = try_receive(ssl_sock)
                    if response and "HTTP/" in response:
                        return "(4) HTTPS server", response
            except (ssl.SSLError, TimeoutError):
                pass

        # Case 3
        with socket.create_connection((ip, port), timeout=3) as s:
            # 3) HTTP server
            s.send(b'GET / HTTP/1.0\r\n\r\n')
            response = try_receive(s)
            if response and "HTTP/" in response:
                return "(3) HTTP server", response

        # Case 6
        with socket.create_connection((ip, port), timeout=3) as s:
            try:
                with context.wrap_socket(s, server_hostname=ip) as ssl_sock:
                    ssl_sock.send(b'\r\n\r\n\r\n\r\n')
                    response = try_receive(ssl_sock)
                    if response:
                        return "(6) Generic TLS server", response
            except (ssl.SSLError, TimeoutError) as e:
                print(e)
                pass

        # Case 5
        with socket.create_connection((ip, port), timeout=3) as s:
            s.send(b'\r\n\r\n\r\n\r\n')
            response = try_receive(s)
            if response:
                return "(5) Generic TCP server", response
        
    except (socket.timeout, ConnectionRefusedError) as e:
        print(traceback.format_exc())
        print(e)
        return "Error", None
    
    return "Unknown", None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Perform a TCP SYN scan.")
    parser.add_argument("ip", help="Target IP address")
    parser.add_argument("-p", help="Port range (e.g. 80 or 20-100)")

    args = parser.parse_args()

    if args.p:
        if '-' in args.p:
            lower, upper = map(int, args.p.split('-'))
            ports = range(lower, upper + 1)
        else:
            ports = (int(args.p),)
    else:
        ports = (21, 22, 23, 25, 80, 110, 143, 443, 587, 853, 993, 3389, 8080)

    for port in ports:
        if syn_scan(args.ip, port):
            print(f"Host: {args.ip}:{port}")
            type, response = get_port_type(args.ip, port)
            print(f"Type: {type}")
            print(f"Response: {response}")
            print()