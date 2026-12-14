# Script 6: Process monitoring

# Real-world scenario: Your application process unexpectedly stops. You need to verify whether the process is running.

import psutil

process_name = "python"

found = False

for process in psutil.process_iter(
     ["pid", "name", "status"] 
):

    try:
        name = process.info["name"]

        if name and process_name.lower() in name.lower():

            found = True
 
            print("Process Found")
            print("PID:", process.info["pid"])
            print("Name:", name)
            print("Status:", process.info["status"])

    except (psutil.NoSuchProcess, psutil.AccessDenied):
        continue

if not found:
    print("ALERT: Process not running")    
