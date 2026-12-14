# Script 10: Kubernetes pod monitoring

# Since you are already practicing Kubernetes, Kind, Jenkins and ArgoCD, this is an important exercise.

# Real-world scenario: A production deployment has multiple pods. You need to identify pods that are not running.


import subprocess

try:
  
    result = subprocess.run(
        ["kubectl", "get", "pods", "-A", "-o", "wide"],
        capture_output= True,
        text=True,
        check=True
    )

    print("----------- KUBERNETES POD STATUS -------------")

    print(result.stdout)

    for line in result.stdout.splitlines()[1:]:

        columns = line.split()

        if len(columns) >= 4:

            namespace = columns[0] 
            pod_name = columns[1]
            status = columns[3]

        if status != "Running" and status != "Completed":

            print(
                f"ALERT: {pod_name} "
                f"in namespace {namespace} "
                f"is {status} "
            )

except FileNotFoundError:
    print("Kubernetes command not found") 

except subprocess.CalledProcessError as error:
    print("Kubernetes command failed")
    print(error.stderr)


   
