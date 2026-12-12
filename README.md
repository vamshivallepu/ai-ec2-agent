# AI-Powered AWS EC2 Management Agent

An AI-powered AWS EC2 management agent that allows users to manage EC2 instances using natural-language instructions.

## Project Overview

This project combines a Large Language Model (LLM), Python, and AWS Boto3 to translate natural-language requests into AWS EC2 operations.

For example:

"Create one Ubuntu EC2 instance"

The AI interprets the request, selects the appropriate Python function, and asks the user for confirmation before executing the AWS operation.

## Architecture

User Request
    |
    v
Python AI Agent
    |
    v
Groq LLM
    |
    v
Tool / Function Calling
    |
    v
Python EC2 Manager
    |
    v
AWS Boto3
    |
    v
Amazon EC2

## Features

- Natural-language interaction with AWS EC2.
- List EC2 instances.
- Start existing EC2 instances.
- Stop existing EC2 instances.
- Create an Ubuntu EC2 instance.
- User confirmation before executing operations.
- Basic duplicate-instance protection.
- AWS error handling.

## Technologies Used

- Python
- Groq API
- LLM Function Calling
- AWS Boto3
- Amazon EC2
- AWS CLI
- PowerShell

## Project Structure

    ai-ec2-agent/
    |
    |-- agent.py
    |-- aws_connection.py
    |-- ec2_manager.py
    |-- llm_client.py
    |-- requirements.txt
    |-- .gitignore
    |-- README.md

## Prerequisites

- Python 3
- AWS account or AWS learning playground
- AWS CLI
- Groq API key
- AWS credentials with the required EC2 permissions

## Setup Instructions

### 1. Clone the repository

    git clone <YOUR_GITHUB_REPOSITORY_URL>
    cd ai-ec2-agent

### 2. Create a virtual environment

    py -m venv venv

### 3. Activate the environment

On Windows PowerShell:

    .\venv\Scripts\Activate.ps1

### 4. Install dependencies

    pip install -r requirements.txt

### 5. Configure credentials

Configure AWS credentials using your environment or AWS CLI profile.

Set your Groq API key in PowerShell:

    $env:GROQ_API_KEY = "YOUR_GROQ_API_KEY"

Never commit API keys, AWS credentials, or private SSH keys to GitHub.

### 6. Run the agent

    py agent.py

Enter a natural-language request when prompted.

## Security

- User confirmation is required before supported EC2 operations.
- AWS credentials are supplied through the local environment.
- API keys should never be hardcoded or committed.
- Review every requested AWS operation before confirming it.

## Future Improvements

- Add support for additional AWS services.
- Improve validation and error handling.
- Add a web-based dashboard.
- Introduce more advanced agent planning and monitoring.

## Author

AI and Cloud Engineering Project
