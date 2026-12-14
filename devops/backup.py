# DevOps Python scripts

# These exercises will help you automate repetitive DevOps activities.

# Script 8: Automate backup of application files

# Real-world scenario: Before deployment, you need to take a backup of application configuration files.

import shutil
import os
from datetime import datetime

source = "logs"

backup_folder = "reports/backups"

os.makedirs(backup_folder, exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

destination = f"{backup_folder}/backup_{timestamp}"

try:
    
    shutil.copytree(source, destination) 

    print("Backup Completed Successfully")
    print("Backup location:", destination)

except Exception as error:
    
    print("Backup failed:", error)




