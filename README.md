# TCP Port Scanner

A Python network reconnaissance tool that performs TCP SYN scans and identifies service types on open ports.

## Overview

This project demonstrates network programming concepts including raw packet manipulation, socket programming, and TLS/SSL communication. Built as a learning exercise to understand port scanning techniques and service fingerprinting.

## Features

- **SYN Scanning**: Implements TCP SYN scan using Scapy for stealthy port detection
- **Service Fingerprinting**: Identifies 6 different service types through banner grabbing and protocol testing
- **Multiple Connection Methods**: Tests both plaintext TCP and TLS-encrypted connections
- **Flexible Scanning**: Supports single ports, port ranges, or predefined common ports

## Technologies Used

- **Python 3**: Core programming language
- **Scapy**: Raw packet manipulation for SYN scanning
- **Socket**: TCP connection handling and banner grabbing
- **SSL/TLS**: Secure connection testing and certificate handling

## Service Detection Logic

The scanner attempts to identify services in a specific order:

1. **TCP server-initiated**: Server sends banner immediately (e.g., SSH, FTP)
2. **TLS server-initiated**: Server sends data over TLS without prompt
3. **HTTP server**: Responds to HTTP GET requests
4. **HTTPS server**: Responds to HTTPS GET requests over TLS
5. **Generic TCP server**: Responds to arbitrary data
6. **Generic TLS server**: Responds to arbitrary data over TLS

## Usage Examples

Scan common ports:
```bash
sudo python3 port_scanner.py 192.168.1.1
```

Scan specific port:
```bash
sudo python3 port_scanner.py 192.168.1.1 -p 80
```

Scan port range:
```bash
sudo python3 port_scanner.py 192.168.1.1 -p 1-1000
```

## Technical Concepts Demonstrated

- Raw socket programming with Scapy
- TCP three-way handshake manipulation
- SSL/TLS context management
- Banner grabbing techniques
- Protocol detection and fingerprinting
- Error handling for network timeouts and connection failures

## Requirements

- Python 3.6+
- Scapy library
- Root/Administrator privileges (for SYN scanning)

## Note

This tool was created for educational purposes to demonstrate network programming and security concepts. Use only on networks you own or have explicit permission to test.