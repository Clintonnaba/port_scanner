import socket
import time
import threading
import queue
from scanner.port_result import PortResult


class PortScanner:
    """
    PortScanner performs TCP connect scans on target ports.
    """

    def __init__(self, target: str, timeout: float = 1.0):
        self.target = target
        self.timeout = timeout

    def scan_port(self, port: int) -> PortResult:
        """
        Scans a single TCP port using TCP connect scan.

        Args:
            port (int): Port number to scan

        Returns:
            PortResult: Result of the port scan
        """
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(self.timeout)

        start_time = time.time()

        try:
            result = sock.connect_ex((self.target, port))
            response_time = time.time() - start_time

            if result == 0:
                status = "OPEN"
            else:
                status = "CLOSED"

        except socket.timeout:
            response_time = time.time() - start_time
            status = "FILTERED"

        except Exception:
            response_time = time.time() - start_time
            status = "ERROR"

        finally:
            sock.close()

        return PortResult(port, status, response_time)

    def scan_ports(self, start_port: int, end_port: int) -> list[PortResult]:
        """
        Scans a range of TCP ports using TCP connect scan.

        This method iterates through each port in the specified range and calls
        scan_port() for each one, storing the results in a list.

        Args:
            start_port (int): Starting port number (inclusive)
            end_port (int): Ending port number (inclusive)

        Returns:
            list[PortResult]: List of PortResult objects for each scanned port

        Raises:
            ValueError: If port range is invalid (outside 1-65535 or start > end)
        """
        # Validate port range
        if start_port < 1 or end_port > 65535:
            raise ValueError("Port range must be between 1 and 65535")
        if start_port > end_port:
            raise ValueError("Start port must be less than or equal to end port")

        # Initialize list to store results
        results = []

        # Iterate through each port in the range (O(n) time complexity)
        for port in range(start_port, end_port + 1):
            # Call scan_port() for each port and store the result
            result = self.scan_port(port)
            results.append(result)

        return results

    def scan_ports_threaded(self, start_port: int, end_port: int, thread_count: int = 10) -> list[PortResult]:
        """
        Scans a range of TCP ports using multithreaded TCP connect scan.

        This method uses a thread pool to scan multiple ports concurrently.
        Ports are placed in a queue, and worker threads fetch ports from the
        queue, call scan_port() for each, and store results in a shared list
        with thread-safe access.

        Args:
            start_port (int): Starting port number (inclusive)
            end_port (int): Ending port number (inclusive)
            thread_count (int): Number of worker threads to use (default: 10)

        Returns:
            list[PortResult]: List of PortResult objects for each scanned port

        Raises:
            ValueError: If port range is invalid (outside 1-65535 or start > end)
        """
        # Validate port range
        if start_port < 1 or end_port > 65535:
            raise ValueError("Port range must be between 1 and 65535")
        if start_port > end_port:
            raise ValueError("Start port must be less than or equal to end port")

        # Create a queue and add all ports to scan
        port_queue = queue.Queue()
        for port in range(start_port, end_port + 1):
            port_queue.put(port)

        # Shared list to store results with thread-safe access
        results = []
        results_lock = threading.Lock()

        def worker():
            """
            Worker thread function that fetches ports from the queue,
            scans them using scan_port(), and appends results safely.
            """
            while True:
                try:
                    # Get a port from the queue (timeout to exit when queue is empty)
                    port = port_queue.get(timeout=0.1)
                    # Scan the port
                    result = self.scan_port(port)
                    # Thread-safe append to shared results list
                    with results_lock:
                        results.append(result)
                    # Mark task as done
                    port_queue.task_done()
                except queue.Empty:
                    # Queue is empty, worker can exit
                    break

        # Create and start worker threads
        threads = []
        for _ in range(thread_count):
            thread = threading.Thread(target=worker)
            thread.start()
            threads.append(thread)

        # Wait for all threads to complete
        for thread in threads:
            thread.join()

        return results
