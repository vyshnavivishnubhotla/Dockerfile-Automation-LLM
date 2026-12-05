
import os
import requests

# Step 1: Find the project folder
project_folder = os.path.dirname(os.path.abspath(__file__))

# Step 2: Read the application files
files_to_read = ["app.py", "requirements.txt"]
project_information = ""

for filename in files_to_read:
    file_path = os.path.join(project_folder, filename)

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()

    project_information += f"\n--- {filename} ---\n{content}\n"

# Step 3: Prepare instructions for the AI model
prompt = f"""
You are an expert DevOps engineer.

Analyze this Python application:
{project_information}

Generate a Dockerfile for this Flask application.

Requirements:
1. Use Python 3.12 slim as the base image.
2. Set the working directory to /app.
3. Install dependencies from requirements.txt.
4. Copy the application files.
5. Expose port 5000.
6. Start the application using Python app.py.

Return only Dockerfile content.
Do not include Markdown code fences.
"""

# Step 4: Connect to the local AI model
print("Connecting to the local AI model...")

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "qwen2.5-coder:3b",
        "prompt": prompt,
        "stream": False
    },
    timeout=600
)

response.raise_for_status()

# Step 5: Get the generated Dockerfile
dockerfile_content = response.json()["response"].strip()

# Step 6: Save the Dockerfile
dockerfile_path = os.path.join(project_folder, "Dockerfile")

with open(dockerfile_path, "w", encoding="utf-8") as file:
    file.write(dockerfile_content + "\n")

print("Dockerfile generated successfully!")
print("Saved at:", dockerfile_path)
