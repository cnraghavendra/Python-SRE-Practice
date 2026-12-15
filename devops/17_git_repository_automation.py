# Script 17 – Git Repository Automation

# Real-world scenario: Automate Git status checking, adding changes, committing and pushing code to GitHub.

import subprocess

REPO_PATH = "./"

def run_git(command):

    result = subprocess.run(
        ["git"] + command,
        cwd=REPO_PATH,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    return result.stdout.strip()

try:
    
    print("Checking Git Status")

    print(run_git(["status", "-sb"]))

    print("\n Adding files")

    print(run_git(["add", "-A"]))

    status = run_git(["status", "--porcelain"])

    if not status:
        print("No changes to commit.")

    else:
        print("\n Committing changes")

        print(run_git([
            "commit",
            "-m",
            "Automated commit"
        ]))

        print("\n Pushing to GitHub")
   
        print(run_git([
            "push",
            "origin",
            "main"
        ]))

        print("Git automation completed.")

except Exception as error:
    
    print("Git automation failed:", error)
         
