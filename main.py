"""
TCP Port Scanner CLI
ST5062CEM – Programming and Algorithm 2

Entry point for the TCP Port Scanner tool.
"""

import os
from datetime import datetime
from scanner.port_scanner import PortScanner


def display_header():
    """
    Displays the application title and ethical disclaimer.
    """
    print("=" * 60)
    print("TCP Port Scanner")
    print("ST5062CEM – Programming and Algorithm 2")
    print("=" * 60)
    print("\nETHICAL DISCLAIMER:")
    print("This tool is for educational purposes only.")
    print("Only scan systems you own or have explicit permission to scan.")
    print("Unauthorized scanning may violate computer misuse laws.\n")
    print("-" * 60)
    print()


def get_target_input():
    """
    Prompts user for target IP or hostname.

    Returns:
        str: Target IP or hostname
    """
    target = input("Enter target IP or hostname: ").strip()
    if not target:
        raise ValueError("Target cannot be empty")
    return target


def get_port_range():
    """
    Prompts user for start and end port numbers.

    Returns:
        tuple: (start_port, end_port) as integers
    """
    try:
        start_port = int(input("Enter start port (1-65535): ").strip())
        end_port = int(input("Enter end port (1-65535): ").strip())
        return start_port, end_port
    except ValueError:
        raise ValueError("Ports must be valid integers")


def get_scan_mode():
    """
    Prompts user to choose scan mode.

    Returns:
        int: 1 for sequential, 2 for multithreaded
    """
    print("\nScan Mode:")
    print("  1 - Sequential scan")
    print("  2 - Multithreaded scan")
    
    choice = input("Enter choice (1 or 2): ").strip()
    
    if choice == "1":
        return 1
    elif choice == "2":
        return 2
    else:
        raise ValueError("Invalid choice. Please enter 1 or 2")


def get_thread_count():
    """
    Prompts user for number of threads (defaults to 10).

    Returns:
        int: Number of threads to use
    """
    thread_input = input("Enter number of threads (default: 10): ").strip()
    
    if not thread_input:
        return 10
    
    try:
        thread_count = int(thread_input)
        if thread_count < 1:
            raise ValueError("Thread count must be at least 1")
        return thread_count
    except ValueError:
        raise ValueError("Thread count must be a valid integer")


def log_results_to_file(target, start_port, end_port, mode_name, results):
    """
    Writes scan results to a log file in logs/scan_results.txt.

    Args:
        target (str): Target IP or hostname
        start_port (int): Starting port number
        end_port (int): Ending port number
        mode_name (str): Scan mode name
        results (list): List of PortResult objects
    """
    # Ensure logs directory exists
    os.makedirs("logs", exist_ok=True)
    
    # Create timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Open file in append mode
    with open("logs/scan_results.txt", "a", encoding="utf-8") as log_file:
        # Write header information
        log_file.write("\n" + "=" * 60 + "\n")
        log_file.write(f"SCAN LOG - {timestamp}\n")
        log_file.write("=" * 60 + "\n")
        log_file.write(f"Target: {target}\n")
        log_file.write(f"Port Range: {start_port}-{end_port}\n")
        log_file.write(f"Scan Mode: {mode_name}\n")
        log_file.write(f"Total Ports Scanned: {len(results)}\n")
        log_file.write("-" * 60 + "\n")
        
        # Write each result
        for result in results:
            log_file.write(str(result) + "\n")
        
        log_file.write("=" * 60 + "\n\n")


def print_results(results, mode_name):
    """
    Prints scan results in a clean, readable format.

    Args:
        results (list): List of PortResult objects
        mode_name (str): Name of the scan mode used
    """
    print("\n" + "=" * 60)
    print(f"SCAN RESULTS - {mode_name.upper()} MODE")
    print("=" * 60)
    print(f"Total ports scanned: {len(results)}")
    print("-" * 60)
    
    # Print each result
    for result in results:
        print(result)
    
    print("=" * 60)


def main():
    """
    Main CLI function that orchestrates the port scanning process.
    """
    display_header()
    
    try:
        # Get target input
        target = get_target_input()
        
        # Get port range
        start_port, end_port = get_port_range()
        
        # Get scan mode
        scan_mode = get_scan_mode()
        
        # Create PortScanner instance
        scanner = PortScanner(target, timeout=1.0)
        
        # Perform scan based on mode
        if scan_mode == 1:
            # Sequential scan
            print(f"\nScanning ports {start_port}-{end_port} on {target} (Sequential)...")
            results = scanner.scan_ports(start_port, end_port)
            print_results(results, "Sequential")
            # Log results to file
            log_results_to_file(target, start_port, end_port, "Sequential", results)
        
        elif scan_mode == 2:
            # Multithreaded scan
            thread_count = get_thread_count()
            print(f"\nScanning ports {start_port}-{end_port} on {target} (Multithreaded, {thread_count} threads)...")
            results = scanner.scan_ports_threaded(start_port, end_port, thread_count)
            print_results(results, "Multithreaded")
            # Log results to file
            log_results_to_file(target, start_port, end_port, f"Multithreaded ({thread_count} threads)", results)
    
    except ValueError as e:
        print(f"\nError: {e}")
        print("Please try again with valid input.")
    
    except KeyboardInterrupt:
        print("\n\nScan interrupted by user.")
    
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        print("Please check your input and try again.")


if __name__ == "__main__":
    main()
