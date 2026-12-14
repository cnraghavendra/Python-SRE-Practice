# Script 4: CPU, memory and disk monitoring

# Real-world scenario: A production server is slow. You need to check CPU, RAM, and disk utilization.

import psutil 

# CPU monitoring
cpu = psutil.cpu_percent(interval=2)

# Memory monitoring
memory = psutil.virtual_memory()

# Disk monitoring
disk = psutil.disk_usage("/")

print("--------------- SERVER HEALTH REPORT ----------------")

print(f"CPU Usage: {cpu}%")
print(f"Memory Usage: {memory.percent}%")
print(f"Disk Usage: {disk.percent}%")

# CPU alert
if cpu > 80:
    print("ALERT: High CPU usage")

# Memory alert
if memory.percent > 80:
    print(f"ALERT: High Menory Usage")

# Disk alert
if disk.percent > 80:
    print("ALERT: Disk space CRITICAL") 


print("-------------MONITORING COMPLETED -------------------")

