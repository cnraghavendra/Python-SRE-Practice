# Script 13 – HTTP Response-Time Monitoring

# Real-world scenario: Your production API is responding slowly. You need to monitor HTTP response time and identify failures.

import requests
import time

URL = "https://www.google.com"

attempt = 0

try:
    while True:

        try: 
            start_time = time.perf_counter()

            response = requests.get(
                URL,
                timeout=10
            )

            end_time = time.perf_counter()

            response_time = (end_time - start_time) * 1000

            attempt = attempt + 1

            print(f"Attempt: { attempt } ")
            print(f"Status Code: {response.status_code}")
            print(f"Response Time: {response_time:.2f} ms")

            if response.status_code >= 500:
                print("ALERT: Server-side HTTP error")

            elif response.status_code >= 400:
                print("WARNING: Client-side HTTP error")

            elif response.status_code > 2000:
                print("WARNING: API response is low")

            else:
                print("API is healthy")

    
        except requests.RequestException as error:
        
            print(f"API FAILURE: {error}")

        print("-"* 50)
    
        time.sleep(5)   

except KeyboardInterrupt:

    print(f"Exit the script by pressing Ctrl + C")

       

