
# AI-Powered AWS EC2 Management Agent

An AI-powered AWS EC2 management agent that allows users to manage Amazon EC2 instances using natural-language instructions.

## Project Overview

This project integrates a Large Language Model (LLM), Python, and AWS Boto3 to translate natural-language requests into AWS EC2 operations.

Instead of manually navigating the AWS Management Console or remembering CLI commands, users can interact with AWS through simple instructions.

**Example request:**

"Create one Ubuntu EC2 instance"

The AI interprets the request, selects the appropriate Python function, and requests user confirmation before executing the operation through AWS Boto3.

## Architecture

```text
             User Request
                  |
                  v
             Python Agent
                  |
                  v
               Groq LLM
                  |
                  v
          Function / Tool Calling
                  |
                  v
           Python EC2 Manager
                  |
                  v
              AWS Boto3
                  |
                  v
             Amazon EC2
                  |
                  v
            Operation Result
                  |
                  v
             Groq LLM
                  |
                  v
           User Response
```

## Features

- Natural-language interaction with AWS EC2.
- List existing EC2 instances.
- Start existing EC2 instances.
- Stop existing EC2 instances.
- Create an Ubuntu EC2 instance.
- LLM-powered function calling.
- User confirmation before executing supported operations.
- Basic duplicate-instance protection.
- AWS operation error handling.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Groq API | LLM integration |
| LLM Function Calling | Interpreting requests and selecting tools |
| AWS Boto3 | AWS service interaction |
| Amazon EC2 | Virtual server management |
| AWS CLI | AWS configuration and verification |
| PowerShell | Development environment |

## Project Structure

```text
ai-ec2-agent/
│
├── agent.py
├── aws_connection.py
├── ec2_manager.py
├── llm_client.py
├── dryrun.json
├── requirements.txt
├── README.md
└── .gitignore
```

## How It Works

1. The user enters a natural-language request.
2. The Groq LLM interprets the request.
3. The LLM selects an appropriate function using tool calling.
4. The Python agent validates the requested operation.
5. The user is asked to confirm supported EC2 operations.
6. Python executes the selected function using AWS Boto3.
7. AWS returns the operation result.
8. The agent presents the result to the user.

**Important:** The LLM does not directly access AWS. Python and Boto3 execute the actual AWS operations.

## Prerequisites

- Python 3 installed.
- AWS account or AWS learning playground.
- AWS CLI installed and configured.
- Groq API key.
- AWS credentials with the required EC2 permissions.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/vamshivallepu/ai-ec2-agent.git
cd ai-ec2-agent
```

### 2. Create a virtual environment

```powershell
py -m venv venv
```

### 3. Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
pip install -r requirements.txt
```

### 5. Configure AWS credentials

Configure your AWS credentials using AWS CLI or environment variables.

For PowerShell:

```powershell
$env:AWS_ACCESS_KEY_ID="YOUR_AWS_ACCESS_KEY"
$env:AWS_SECRET_ACCESS_KEY="YOUR_AWS_SECRET_KEY"
$env:AWS_DEFAULT_REGION="us-east-1"
```

If your AWS environment provides a session token, configure that as well:

```powershell
$env:AWS_SESSION_TOKEN="YOUR_SESSION_TOKEN"
```

### 6. Configure the Groq API key

```powershell
$env:GROQ_API_KEY="YOUR_GROQ_API_KEY"
```

Never hardcode or upload actual AWS credentials, API keys, or session tokens to GitHub.

### 7. Run the application

```powershell
py agent.py
```

Enter a natural-language instruction when prompted.

## Example Requests

```text
Show me all my EC2 instances

Start EC2 instance i-xxxxxxxxxxxxxxxxx

Stop EC2 instance i-xxxxxxxxxxxxxxxxx

Create one Ubuntu EC2 instance
```

The application requests confirmation before supported operations are executed.

## Security Considerations

- AWS credentials are configured locally.
- API keys are retrieved through environment variables.
- User confirmation is required before supported EC2 operations.
- Basic duplicate-instance protection is implemented for instance creation.
- The `.gitignore` file excludes virtual environments and sensitive environment files.
- Review AWS operations before confirming them.

## Future Improvements

- Support additional AWS services such as S3 and Lambda.
- Improve input validation and error handling.
- Add a web-based management dashboard.
- Introduce advanced AI agent planning.
- Implement enhanced monitoring and logging.
- Add automated testing.

## Author

**Vamshi Vallepu**

MSc Software Design – Cloud Native Computing

GitHub: https://github.com/vamshivallepu
