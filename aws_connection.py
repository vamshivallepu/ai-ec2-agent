
import boto3

# Connect to AWS EC2
ec2 = boto3.client("ec2", region_name="us-east-1")

# Retrieve EC2 instance information
response = ec2.describe_instances()

print("Successfully connected to AWS!")

for reservation in response["Reservations"]:
    for instance in reservation["Instances"]:
        print("Instance ID:", instance["InstanceId"])
        print("Instance State:", instance["State"]["Name"])
