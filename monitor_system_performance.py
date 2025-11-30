import psutil       
import time         

def monitor_cpu(threshold=80):
    print("Monitoring CPU usage...\n")

    try:
        while True: 
            cpu_usage = psutil.cpu_percent(interval=5)  

            if cpu_usage > threshold:
                print(f"CPU usage exceeds threshold: {cpu_usage}%")
            else:
                print(f"CPU usage is normal: {cpu_usage}%")

            time.sleep(1)  

    except Exception as e:
        print(f"❌ An error occurred: {e}")

monitor_cpu(threshold=80)