# Script 19 – AWS EC2 Instance Monitoring Using Boto3

# Real-world scenario: You have multiple EC2 instances and need to monitor their current state.

import boto3
import os

REGION = os.getenv("AWS_DEFAULT_REGION", "ap-south-1")

ec2 = boto3.client(
    "ec2",
    region_name = REGION
)


try:
    
    response = ec2.describe_instances()

    print("EC2 Instance Monitoring")
    print("-" * 50)

    for reservation in response["Reservations"]:

        for instance in reservation["Instances"]:

            instance_id = instance["InstacncesId"]

            state = instance["State"]["Name"]

            instance_type = instance["InstanceType"]

            print(f"Instance ID: {instance_id} ")
            print(f"Instance Type: {instance_type} ")
            print(f"State: {state} ")

            if state != "running":
                print("ALERT: EC2 instance is not running")

            print("-" * 50)

except Exception as error:
    
    print("AWS monitoring error", error)
