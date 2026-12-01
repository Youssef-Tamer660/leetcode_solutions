"""
Simple TCP Port Scanner - Stage 1 (single port check)
Tests whether one TCP port on a target host is open or closed.
For authorized testing only (e.g., your own device or systems
you have explicit permission to scan).
"""

import socket  # built-in Python library for network connections


def scan_port(host, port):
    """
    Attempt a TCP connection to a single port.

    Args:
        host: target IP address or hostname (str)
        port: port number to test (int)

    Returns:
        True if the port is open, False otherwise.
    """
    # AF_INET = IPv4 addresses, SOCK_STREAM = TCP (connection-based protocol)
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Give up after 0.5s so closed/filtered ports don't hang the program.
    # Without this, connect can wait 30+ seconds on some targets.
    s.settimeout(0.5)

    # connect_ex() returns an error code instead of raising an
    # exception like connect() does - much safer for scanning.
    # 0 means the connection succeeded -> port is open.
    result = s.connect_ex((host, port))

    # Always release the socket so repeated scans don't
    # exhaust system resources.
    s.close()

    return result == 0  # convert error code to a clean True/False


# --- Test section ---
# 127.0.0.1 = localhost (this device). Scanning your own machine
# is always safe and legal - perfect for learning and testing.
host = "127.0.0.1"
port = 8000  # standard HTTP port (try 8000 if a local test server is running)

if scan_port(host, port):
    print(f"Port {port} on {host} is OPEN")
else:
    print(f"Port {port} on {host} is CLOSED")
