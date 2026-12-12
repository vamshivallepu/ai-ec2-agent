
import os
import json
from groq import Groq

from ec2_manager import (
    list_ec2_instances,
    start_ec2_instance,
    stop_ec2_instance,
    create_ec2_instance
)

# 1. Connect to Groq
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key is missing!")

client = Groq(api_key=api_key)
MODEL = "openai/gpt-oss-20b"


# 2. Define available AI tools
tools = [
    {
        "type": "function",
        "function": {
            "name": "list_ec2_instances",
            "description": "List all EC2 instances.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "start_ec2_instance",
            "description": "Start an existing EC2 instance.",
            "parameters": {
                "type": "object",
                "properties": {
                    "instance_id": {"type": "string"}
                },
                "required": ["instance_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "stop_ec2_instance",
            "description": "Stop an existing EC2 instance.",
            "parameters": {
                "type": "object",
                "properties": {
                    "instance_id": {"type": "string"}
                },
                "required": ["instance_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_ec2_instance",
            "description": "Create one Ubuntu EC2 instance of type t2.micro.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]


# 3. Get user's request
user_request = input("\nWhat would you like your AWS agent to do? ")

messages = [
    {
        "role": "system",
        "content": (
            "You are an AWS EC2 management assistant. "
            "Use available functions when appropriate. "
            "Never invent instance IDs. "
            "Do not claim an action succeeded unless AWS confirms it."
        )
    },
    {"role": "user", "content": user_request}
]


# 4. Ask Groq to interpret the request
response = client.chat.completions.create(
    model=MODEL,
    messages=messages,
    tools=tools,
    tool_choice="auto",
    temperature=0.2
)

assistant_message = response.choices[0].message


# 5. Execute the selected function
if assistant_message.tool_calls:

    messages.append(
        assistant_message.model_dump(exclude_none=True)
    )

    for tool_call in assistant_message.tool_calls:

        function_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)

        if function_name == "list_ec2_instances":
            print("\nConnecting to AWS EC2...")
            result = list_ec2_instances()

        elif function_name in [
            "start_ec2_instance",
            "stop_ec2_instance"
        ]:
            instance_id = arguments.get("instance_id", "")

            if not instance_id.startswith("i-"):
                result = "Invalid EC2 instance ID."

            else:
                action = (
                    "START"
                    if function_name == "start_ec2_instance"
                    else "STOP"
                )

                print(f"\nRequested action: {action}")
                print(f"Instance ID: {instance_id}")

                confirmation = input(
                    f"Are you sure you want to {action} "
                    f"this instance? (yes/no): "
                )

                if confirmation.strip().lower() == "yes":
                    try:
                        if action == "START":
                            result = start_ec2_instance(instance_id)
                        else:
                            result = stop_ec2_instance(instance_id)
                    except Exception as error:
                        result = f"AWS operation failed: {error}"
                else:
                    result = "Action cancelled by the user."

        elif function_name == "create_ec2_instance":

            print("\nRequested action: CREATE EC2 INSTANCE")
            print("Instance type: t2.micro")
            print("Operating system: Ubuntu 24.04")

            confirmation = input(
                "Are you sure you want to create an EC2 instance? (yes/no): "
            )

            if confirmation.strip().lower() == "yes":
                try:
                    result = create_ec2_instance()
                except Exception as error:
                    result = f"AWS operation failed: {error}"
            else:
                result = "Instance creation cancelled by the user."

        else:
            result = "This function is not available."

        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": json.dumps(result, default=str)
        })

    # 6. Get AI response
    final_response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.2
    )

    print("\nAI AGENT RESPONSE:")
    print(final_response.choices[0].message.content)

else:
    print("\nAI RESPONSE:")
    print(assistant_message.content)
