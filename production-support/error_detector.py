# Script 2: Detect application failures from logs

# Real-world scenario: You want to identify failed database connections and HTTP 500 errors automatically.


import os

log_file= os.path.expanduser("~/Documents/Main-Project/Python-SRE-Practice/logs/application.log")

keywords = [
   "ERROR",
   "FAILED",
   "500",
   "TIMEOUT",
   "CONNECTION REFUSED"
]

with open(log_file, "r") as file:

    for line_number, line in enumerate(file, start=1):

        for keyword in keywords:
            
            if keyword in line.upper():

                print(
                    f"Line {line_number} : "
                    f"{keyword} detected: {line.strip()}"
                )
                break
                
        
