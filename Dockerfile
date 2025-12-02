FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install prometheus client
RUN pip install --no-cache-dir prometheus-client==0.19.0

# Copy the exporter script
COPY exporter.py /app/exporter.py

# Make the script executable
RUN chmod +x /app/exporter.py

# Expose the metrics port
EXPOSE 8000

# Run the exporter
CMD ["python", "/app/exporter.py"]