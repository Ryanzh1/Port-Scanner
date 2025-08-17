import sqlite3
import logging
import os

DB_PATH = os.getenv("PORTSCAN_DB_PATH", "portscan_results.db")

def init_db():
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS scans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sender_ip TEXT,
                host TEXT,
                open_tcp_ports TEXT,
                open_udp_ports TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        conn.close()
    except Exception as e:
        logging.error({"event": "init_db_failed", "error": str(e)})

def insert_scan(sender_ip, host, tcp_ports, udp_ports):
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute(
            "INSERT INTO scans (sender_ip, host, open_tcp_ports, open_udp_ports) VALUES (?, ?, ?, ?)",
            (sender_ip, host, tcp_ports, udp_ports)
        )
        conn.commit()
        conn.close()
    except Exception as e:
        logging.error({"event": "insert_scan_failed", "sender_ip": sender_ip, "host": host, "error": str(e)})