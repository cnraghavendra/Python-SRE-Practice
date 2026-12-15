# Script 18 – Kubernetes Deployment Checker

# Real-world scenario: A Kubernetes deployment is not healthy. You need to check desired replicas, available replicas and pod status.

import subprocess
import json

NAMESPACE = "default"
#NAMESPACE = "chai-app"
DEPLOYMENT = "jenkins-demo"
#DEPLOYMENT = "chai-app"


def run_kubectl(command):

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )


    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    return result.stdout

try:

    output = run_kubectl([
        "kubectl",
        "get",
        "deployment",
        DEPLOYMENT, 
        "-n",
        NAMESPACE,
        "-o",
        "json"
    ])

    deployment = json.loads(output)

    desired = deployment["spec"].get("replicas", 1)

    available = deployment["status"].get(
        "availableReplicas", 0
    )

    ready = deployment["status"].get(
        "readyReplicas", 0
    )

    print(f"Deployment: {DEPLOYMENT}")
    print(f"Desired Replicas: {desired}")
    print(f"Ready Replicas: {ready}")
    print(f"Available Replicas: {available}")

    if available == desired:
        print("DEPLOYMENT HEALTHY")
    else:
        print("ALERT: DEPLOYMENT NOT HEALTHY")

    print("\n Pod Status:")


    pods = run_kubectl([
        "kubectl",
        "get",
        "pods",
        "-n",
        NAMESPACE,
        "-o",
        "wide"
    ])

    print(pods)

except Exception as error:
    
    print("Kubernetes check failed:", error)
