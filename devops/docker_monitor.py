# Script 9: Docker container monitoring using Python

# Real-world scenario: You need to check whether your Docker containers are running or stopped.

import subprocess

try: 
    
    result = subprocess.run(
        ["docker", "ps", "-a"],
        capture_output=True,
        text=True,
        check=True
    )

    print("----------- DOCKER CONTAINERS --------------")


    print(result.stdout)


except FileNotFoundError:
    print("Docker command not found")

except subprocess.CalledProcessError as error:
    print("Docker command failed")
    print(error.stderr)   

