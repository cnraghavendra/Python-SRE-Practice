# Script 3: API health check
# Real-world scenario: Your production application has an API endpoint. You need to check whether it is responding successfully.

import requests

url = "https://httpbin.org/status/200"

try: 

    response = requests.get(url, timeout=5)

    if response.status_code == 200:
        print("API STATUS: HEALTH")

    else:
        print("API status : UNHEALTH")
        print("Status code:", response.status_code)

except requests.exceptions.Timeout:
    print("ALERT: API requests timed out")

except requests.exceptions.ConnectionError: 
    print("ALERT: Unable to connect to API")

except requests.exceptions.RequestException as error: 
    prinnt("API ERROR:", error)


    
