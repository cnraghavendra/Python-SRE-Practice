import re 
from collections import Counter

LOG_FILE = "/Users/raghavendracn/Documents/Main-Project/Python-SRE-Practice/logs/application.log"

failed_attempts = Counter()

pattern = re.compile(
    r"Failed password for (?:invalid user )?(\S+) from (\S+)"

try: 
    
    with open (LOG_FILE, "r") as file:

        for line in file:
    
            match = pattern.search(line)

            if match:

                username = match.group(1)
                ip_address = match.group(2)

                failed_attempts[ip_address] += 1

    print("\n Failed login Report ")

    for ip, count in failed_attempts.most_common():

        print(f"IP: {ip} | Failed Attempts: {count}")

        if count >= 5:
            print(f"ALERT: Multiple failed login from {ip}")

    except PermissionFoundError:
        print("Permission denied. Check log file permissions.")               

    except FileNotFoundError:
        print("Authentication log on tofound.")
