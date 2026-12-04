"""Check the status of one TCP port on a host you are authorized to test."""

import argparse
import socket


def check_port(host: str, port: int, timeout: float = 3.0) -> dict:
    """Attempt one TCP connection and return a classified result.

    OPEN means the TCP connection was accepted.
    CLOSED means the target actively refused the connection.
    FILTERED_OR_UNREACHABLE means no conclusive response was received.
    """
    if not host or not host.strip():
        raise ValueError("Host cannot be empty.")
    if not 1 <= port <= 65535:
        raise ValueError("Port must be between 1 and 65535.")
    if timeout <= 0:
        raise ValueError("Timeout must be greater than zero.")

    try:
        with socket.create_connection((host.strip(), port), timeout=timeout):
            return {
                "host": host.strip(),
                "port": port,
                "status": "OPEN",
                "message": "The TCP connection was accepted.",
            }
    except ConnectionRefusedError:
        return {
            "host": host.strip(),
            "port": port,
            "status": "CLOSED",
            "message": "The connection was actively refused by the target.",
        }
    except socket.timeout:
        return {
            "host": host.strip(),
            "port": port,
            "status": "FILTERED_OR_UNREACHABLE",
            "message": "The connection attempt timed out; a firewall or network issue may be involved.",
        }
    except socket.gaierror as exc:
        return {
            "host": host.strip(),
            "port": port,
            "status": "ERROR",
            "message": f"Hostname could not be resolved: {exc}",
        }
    except OSError as exc:
        return {
            "host": host.strip(),
            "port": port,
            "status": "ERROR",
            "message": f"Network error: {exc}",
        }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Check one TCP port on a host you own or are authorized to test."
    )
    parser.add_argument("host", nargs="?", help="Hostname or IP address")
    parser.add_argument("port", nargs="?", type=int, help="TCP port (1-65535)")
    parser.add_argument(
        "--timeout", type=float, default=3.0,
        help="Connection timeout in seconds (default: 3)"
    )
    args = parser.parse_args()

    host = args.host or input("Enter hostname or IP address: ").strip()
    try:
        port = args.port if args.port is not None else int(input("Enter TCP port (1-65535): "))
        result = check_port(host, port, args.timeout)
    except ValueError as exc:
        parser.error(str(exc))

    print("\n--- TCP Port Status Report ---")
    print(f"Host:   {result['host']}")
    print(f"Port:   {result['port']}")
    print(f"Status: {result['status']}")
    print(f"Details: {result['message']}")


if __name__ == "__main__":
    main()
