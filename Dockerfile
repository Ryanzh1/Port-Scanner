FROM python:3.11-slim

WORKDIR /app

# Copy all project files
COPY . .

# Install dependencies
RUN pip install flask python-json-logger

# Expose the receiver port (default 5000)
EXPOSE 5000

# Set environment variables for sensible defaults (can be overridden at runtime)
ENV PORTSCAN_RECEIVER_PORT=5000
ENV PORTSCAN_DB_PATH=portscan_results.db
ENV PORTSCAN_LOG_LEVEL=INFO

# Start the Flask app
CMD ["python", "app.py"]
