# Script 20 – Automated Incident Report Generator

# Real-world scenario: After a production incident, you need to generate an incident report from application logs.

import re
import json
from datetime import datetime
from pathlib import Path
from collections import Counter


LOG_FILE = Path("logs/application.log")

REPORT_FILE = Path("reports/incident_report.json") 

REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

errors = []
error_counts = Counter()

pattern = re.compile(r"\b(ERROR|CRITICAL|FATAL)\b")

try:

    with LOG_FILE.open("r") as file:

        for line in file: 
 
            match = pattern.search(line)

            if match:
                
                level = match.group(1)

                errors.append(line.strip())

                error_counts[level] += 1

    report = {
        "report_generated": datetime.now().isoformat(),
        "log_file": str(LOG_FILE),
        "total_errors": len(errors),
        "error_summary": dict(error_counts),
        "incident_details": errors
    }

    with REPORT_FILE.open("w") as file:
        
        json.dump(report, file, indent=4)
   
    print("Incident report generated successfully")

    print(f"Total Errors: {len(errors)}")

    print(f"Report Location: {REPORT_FILE}")

except FileNotFoundError:
    
    print("Application log file not found.")

