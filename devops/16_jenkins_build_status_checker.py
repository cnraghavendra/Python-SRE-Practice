# Script 16 – Jenkins Build Status Checker

# Real-world scenario: You need to monitor Jenkins pipeline execution and identify failed builds automatically.

import requests
import os

JENKINS_URL = os.getenv("JENKINS_URL")
USERNAME = os.getenv("JENKINS_USERNAME")
API_TOKEN = os.getenv("JENKINS_API_TOKEN")


JOB_NAME="first-jenkins-freestyle-job"

url = (
    f"{JENKINS_URL}/job/{JOB_NAME}/lastBuild/api/json"
)

try:
    
    response = requests.get(
        url,
        auth=(USERNAME, API_TOKEN),
        timeout=10
    )

    response.raise_for_status()

    build = response.json()

    build_number = build.get("number")
    result = build.get("result")
    building = build.get("building")

    print(f"Job: {JOB_NAME}")
    print(f"Build Number: {build_number}")
    print(f"Building: {building}")
    print(f"Result: {result}")

    if building:
        print("BUILD IS RUNNING")

    elif result == "SUCCESS":
        print("BUILD SUCCESSFUL")

    elif result == "FAILURE":
        print("ALERT: BUILD FAILED")
 
    else:
        print("BUILD STATUS:", result)

except requests.ResquestException as error:
    
    print("Jenkins API Error:", error)   
