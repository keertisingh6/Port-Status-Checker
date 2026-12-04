# TCP Port Status Checker

A small Python command-line utility that checks whether **one specified TCP port** on a host is accepting connections. It is designed for learning socket programming and basic network troubleshooting.

## Features

- Checks a single host and TCP port per run.
- Reports `OPEN`, `CLOSED`, `FILTERED_OR_UNREACHABLE`, or `ERROR`.
- Configurable connection timeout.
- Validates port numbers (1–65535) and timeout values.
- Uses Python's standard-library `socket` module; no third-party runtime dependencies.
- Includes automated unit tests and GitHub Actions CI.

## Requirements

- Python 3.10 or newer
- No third-party packages required

## Run interactively

```bash
python port_checker.py
```

Enter a hostname or IP address and a TCP port when prompted.

## Run with command-line arguments

```bash
python port_checker.py example.com 443
python port_checker.py 127.0.0.1 8000 --timeout 5
```

## Status meanings

| Status | Meaning |
|---|---|
| OPEN | The TCP connection was accepted. |
| CLOSED | The target actively refused the connection. |
| FILTERED_OR_UNREACHABLE | The connection timed out; filtering or a network problem may be responsible. |
| ERROR | The hostname could not be resolved or another socket/network error occurred. |

A timeout does **not** prove that a firewall is present. Results depend on routing, firewall rules, host availability, service configuration and network conditions.

## Run tests

```bash
python -m unittest discover -s tests -v
```

Tests mock socket connections; they do not scan external systems or require internet access.

## Example

```text
$ python port_checker.py 127.0.0.1 8000
--- TCP Port Status Report ---
Host:   127.0.0.1
Port:   8000
Status: CLOSED
Details: The connection was actively refused by the target.
```

This is an illustrative example. Your actual result will depend on whether a service is listening on that port.

## Responsible use

Only test systems and ports you own or have explicit permission to assess. This project intentionally checks one explicitly supplied TCP port per execution; it is not a port-range scanner. It does not attempt authentication, exploit services, or modify the target system.

## Project structure

```text
Port-Status-Checker/
├── .github/
│   └── workflows/
│       └── tests.yml
├── tests/
│   └── test_port_checker.py
├── port_checker.py
├── README.md
└── .gitignore
```

## License

No license has been specified.
