# Script 7: Continuous server monitoring

# Real-world scenario: You need to monitor server utilization continuously rather than running the script manually.

import psutil
import time
from datetime import datetime

while True:

    cpu = psutil.cpu_percent(interval=1)
    
    memory = psutil.virtual_memory().percent

    disk = psutil.disk_usage("/").percent

    timestamp = datetime.now()

    print("\n", timestamp)

    print("CPU:", cpu, "%")

    print("Memory:", memory, "%")

    print("Disk:", disk, "%")

    if cpu > 80:
        print("ALERT: High CPU")

    if memory > 80:
        print("ALERT: High Memory") 
 
    if disk > 80:
        print("ALERT: High Disk")

    time.sleep(5)
 
