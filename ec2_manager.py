
import boto3

REGION = "us-east-1"

# Connect using AWS credentials configured in PowerShell
ec2 = boto3.client("ec2", region_name=REGION)


def list_ec2_instances():
    """Return EC2 instance details as structured data."""

    response = ec2.describe_instances()
    instances = []

    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:
            instances.append({
                "instance_id": instance["InstanceId"],
                "state": instance["State"]["Name"],
                "type": instance["InstanceType"],
                "name": next(
                    (
                        tag["Value"]
                        for tag in instance.get("Tags", [])
                        if tag["Key"] == "Name"
                    ),
                    "Unnamed"
                )
            })

    return instances


def start_ec2_instance(instance_id):
    ec2.start_instances(InstanceIds=[instance_id])
    return f"Start request submitted for {instance_id}"


def stop_ec2_instance(instance_id):
    ec2.stop_instances(InstanceIds=[instance_id])
    return f"Stop request submitted for {instance_id}"


def terminate_ec2_instance(instance_id):
    ec2.terminate_instances(InstanceIds=[instance_id])
    return f"Termination request submitted for {instance_id}"


if __name__ == "__main__":
    print("AI EC2 Management System")
    instances = list_ec2_instances()

    if not instances:
        print("No EC2 instances found.")

    for instance in instances:
        print(instance)


def create_ec2_instance():
    """Create one Ubuntu EC2 instance if one does not already exist."""

    existing_instances = list_ec2_instances()

    for instance in existing_instances:
        if instance["name"] == "AI-Agent-Created":
            if instance["state"] != "terminated":
                return (
                    "Creation cancelled. An AI-Agent-Created instance "
                    f"already exists: {instance['instance_id']} "
                    f"(state: {instance['state']})."
                )

    response = ec2.run_instances(
        ImageId="ami-0a084a1652a5603a3",
        SubnetId="subnet-05744314799a34fe2",
        SecurityGroupIds=["sg-0dd089ac23bcfddd9"],
        MinCount=1,
        MaxCount=1,
        TagSpecifications=[
            {
                "ResourceType": "instance",
                "Tags": [
                    {"Key": "Name", "Value": "AI-Agent-Created"}
                ]
            }
        ]
    )

    instance_id = response["Instances"][0]["InstanceId"]

    return f"EC2 instance creation requested. Instance ID: {instance_id}"
