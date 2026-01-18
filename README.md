# TCP Port Scanner

**Module:** ST5062CEM – Programming and Algorithm 2

## Description

A TCP port scanner implemented in Python for educational purposes. This tool performs TCP connect scanning to identify open, closed, filtered, or error states on target ports. The project demonstrates sequential and multithreaded scanning algorithms with proper thread safety and data structures.

**Note:** This tool is intended for ethical, educational use only. Users are responsible for ensuring they have proper authorization before scanning any network or system.

## Features

- **TCP Connect Scanning**: Basic TCP socket connection scanning methodology
- **Sequential Port Scanning**: Scans multiple ports sequentially using a simple loop algorithm (O(n) complexity)
- **Multithreaded Port Scanning**: Concurrent port scanning using Python threading with queue-based worker threads
- **Custom Data Structure**: PortResult class for structured scan result storage
- **Port Range Validation**: Ensures valid port ranges (1-65535)

## Technologies Used

- Python 3.x
- Standard Library Modules:
  - `socket`: TCP connection scanning
  - `threading`: Multithreaded execution
  - `queue`: Thread-safe queue for port distribution
  - `time`: Response time measurement

## Project Structure

```
port_scanner/
├── scanner/
│   ├── port_scanner.py    # PortScanner class with scanning methods
│   └── port_result.py     # PortResult data structure
├── tests/
│   └── test_port_scanner.py
├── logs/                  # Scan result logs
├── main.py
└── README.md
```

## Basic Usage

### Single Port Scan

```python
from scanner.port_scanner import PortScanner

scanner = PortScanner('127.0.0.1', timeout=1.0)
result = scanner.scan_port(80)
print(result)
```

### Sequential Port Range Scan

```python
scanner = PortScanner('127.0.0.1', timeout=1.0)
results = scanner.scan_ports(start_port=80, end_port=85)

for result in results:
    print(result)
```

### Multithreaded Port Range Scan

```python
scanner = PortScanner('127.0.0.1', timeout=1.0)
results = scanner.scan_ports_threaded(start_port=80, end_port=85, thread_count=10)

for result in results:
    print(result)
```

## Ethical and Legal Disclaimer

This port scanner is developed for educational purposes as part of coursework for ST5062CEM – Programming and Algorithm 2. 

**Important:**
- Only scan systems you own or have explicit written permission to scan
- Unauthorized port scanning may violate computer misuse laws
- The authors and educational institution assume no responsibility for misuse
- Users must comply with all applicable laws and regulations

## License

Educational project - for coursework purposes only.
