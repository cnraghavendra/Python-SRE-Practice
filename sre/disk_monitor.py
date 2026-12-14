# Script 5: Disk space monitoring and alerting

# Real-world scenario: Production servers sometimes run out of disk space because of application logs, temporary files, and backups.

import shutil

path = "/"

total, used, free = shutil.disk_usage(path)

usage_percentage = (used / total) * 100

print("----------- DISK MONITORING -------------")

print(f"Total Disk: {total // (1024**3)} GB")
print(f"Used Disk: {used // (1024**3)} GB")
print(f"Free Disk: {free // (1024**3)} GB")

print(f"Disk Usage: {usage_percentage:.2f}%")

if usage_percentage >= 90:
    print("CRITICAL ALERT: Disk usage above 90%")

elif usage_percentage >= 80:
    print("WARNING: Disk usage above 80%")

else:
    print("Disk Status: HEALTH")

