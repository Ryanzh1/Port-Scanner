# Watchtowr Port Scanner MVP

A cloud-native, cross-platform port scanning service for internal security teams.  
Scans open TCP/UDP ports on endpoints and reports results to a central receiver.

---

## Features

- Scans TCP and UDP ports on any host
- Sender and receiver apps work on MacOS, Linux, Windows, VMs, containers
- Structured logging for observability
- Cloud-native configuration via environment variables
- Results stored persistently with sender info
- Docker and Docker Compose support for easy deployment

---

## Installation

### Manual

Clone the repository and install dependencies:

```sh
git clone https://github.com/Watchtowr/port-scanner-mvp.git
cd port-scanner-mvp
pip install flask python-json-logger requests
```

### Docker

Build the Docker image:

```sh
docker build -t portscan-receiver .
```

Run the container:

```sh
docker run -p 5000:5000 portscan-receiver
```


### Docker Compose

Endpoint testing is supported using Docker Compose. This setup launches one receiver and two scanner containers, each simulating a different endpoint and sending results to the receiver.

To start the full test environment:

```sh
docker compose up
```

**docker-compose.yml overview:**

- `receiver`: Central receiver, stores results in SQLite.
- `scanner1`: Scans `scanme.nmap.org` (TCP: 80,443; UDP: 53).
- `scanner2`: Scans `example.com` (TCP: 22,8080; UDP: 123).

All containers are configurable via environment variables. Results are persisted in a shared volume for easy access.

---


## Usage

### Running the Receiver

```sh
python app.py
```

Or with Docker:

```sh
docker run -p 5000:5000 portscan-receiver
```

### Running the Scanner

```sh
python scanner.py
```

Configure targets and ports via environment variables:

```sh
TARGET_HOST=scanme.nmap.org TCP_PORTS=80,443 UDP_PORTS=53 HTTP_ENDPOINT=http://localhost:5000/receive_ports python scanner.py
```

### Endpoint Testing with Docker Compose

After running `docker compose up`, you will see logs from all containers. The receiver will store results from each scanner in the shared database volume. This simulates multiple endpoints reporting to a central service.

### Example Payload

```json
{
  "host": "scanme.nmap.org",
  "open_tcp_ports": [80, 443],
  "open_udp_ports": [53]
}
```

---

## Configuration

All settings are cloud-native and configurable via environment variables:

| Variable                | Description                                 | Default                |
|-------------------------|---------------------------------------------|------------------------|
| PORTSCAN_DB_PATH        | Path to the SQLite database file            | portscan_results.db    |
| PORTSCAN_LOG_LEVEL      | Logging level (DEBUG, INFO, WARNING, ERROR) | INFO                   |
| PORTSCAN_RECEIVER_PORT  | Port for the Flask receiver application     | 5000                   |
| TARGET_HOST             | Host to scan (scanner)                      | scanme.nmap.org        |
| TCP_PORTS               | TCP ports to scan (comma-separated)         | 80,443,22              |
| UDP_PORTS               | UDP ports to scan (comma-separated)         | 53,123                 |
| HTTP_ENDPOINT           | Receiver endpoint URL (scanner)             | http://localhost:5000/receive_ports |

---

## Considerations

- Designed for internal use; do not scan external hosts without permission.
- For alerting, future contributors can add webhook/email/SIEM integration in the receiver.
- Results are stored in SQLite for easy access and analysis.

---

## About

This MVP is intended for early-stage internal security teams to monitor endpoints for unusual open ports.  
Supports VMs, containers, and laptops across all major operating systems.

---


## Deployment Plan

- Deploy receiver as a container, VM, or serverless function.
- Deploy scanner agents on endpoints (VMs, containers, laptops).
- Use Docker Compose for local endpoint simulation and testing.
- For production, use Kubernetes or cloud orchestration to scale scanners and receivers as needed.

---

## Alerting Plan

To add alerting, extend the receiver to trigger notifications (webhook, email, SIEM) when unusual ports are detected.
