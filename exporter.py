#!/usr/bin/env python3
"""
Prometheus Test Exporter - Toggles metric between 0 and 1 every minute
"""
from prometheus_client import start_http_server, Gauge
import time
import math

# Create a Gauge metric
test_metric = Gauge('test_alert_trigger', 'Test metric that toggles between 0 and 1 every minute')

def update_metric():
    """Update metric based on current minute - toggles every minute"""
    while True:
        # Get current timestamp
        current_time = time.time()
        
        # Calculate minutes since epoch
        minutes_since_epoch = int(current_time / 60)
        
        # Toggle between 0 and 1 based on odd/even minute
        value = minutes_since_epoch % 2
        
        # Set the metric value
        test_metric.set(value)
        
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Metric value set to: {value}")
        
        # Sleep for 10 seconds before checking again
        time.sleep(10)

if __name__ == '__main__':
    # Start HTTP server on port 8000
    print("Starting Prometheus exporter on port 8000...")
    start_http_server(8000)
    print("Exporter started. Metrics available at http://localhost:8000/metrics")
    
    # Start updating the metric
    update_metric()