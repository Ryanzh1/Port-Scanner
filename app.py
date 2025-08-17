from flask import Flask, request, jsonify
from db import init_db, insert_scan
from config import Config
from logging_config import setup_logging
import logging

setup_logging()
app = Flask(__name__)

@app.route("/receive_ports", methods=["POST"])
def receive_ports():
    sender_ip = request.remote_addr
    data = request.get_json()
    host = data.get("host")
    tcp_ports = ",".join(str(p) for p in data.get("open_tcp_ports", []))
    udp_ports = ",".join(str(p) for p in data.get("open_udp_ports", []))

    logging.info(f"Received scan from {sender_ip} for host {host}: TCP={tcp_ports}, UDP={udp_ports}")
    insert_scan(sender_ip, host, tcp_ports, udp_ports)
    return jsonify({"status": "success"}), 200

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=Config.RECEIVER_PORT)
