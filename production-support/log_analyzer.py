# Script 1: Application log analyzer

import os


log_file = os.path.expanduser("~/Documents/Main-Project/Python-SRE-Practice/logs/application.log")

error_count = 0
warning_count = 0
info_count = 0


with open(log_file,"r") as file:

    for line in file: 

        if "ERROR" in line: 
            error_count += 1
            print("ERROR", line.strip())

        elif "WARNING" in line:
            warning_count += 1

        elif "INFO" in line:
            info_count += 1

print("\n---------------APPLICATION LOG SUMMARY---------------")

print("Total Errors:", error_count)
print("Total Warning:", warning_count)
print("Total Info:", info_count)
