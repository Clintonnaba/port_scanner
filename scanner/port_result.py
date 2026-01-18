class PortResult:
    """
    PortResult represents the result of scanning a single port.

    Attributes:
        port (int): Port number scanned
        status (str): OPEN, CLOSED, or FILTERED
        response_time (float): Time taken to respond (seconds)
    """

    def __init__(self, port: int, status: str, response_time: float):
        self.port = port
        self.status = status
        self.response_time = response_time

    def __str__(self):
        return f"Port {self.port}: {self.status} (Response Time: {self.response_time:.2f}s)"

