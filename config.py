import os

class Config:
    # Path to the SQLite database file
    DB_PATH = os.getenv("PORTSCAN_DB_PATH", "portscan_results.db")
    # Logging level (e.g., DEBUG, INFO, WARNING, ERROR)
    LOG_LEVEL = os.getenv("PORTSCAN_LOG_LEVEL", "INFO").upper()
    # Port for the Flask receiver application
    RECEIVER_PORT = int(os.getenv("PORTSCAN_RECEIVER_PORT", "5000"))