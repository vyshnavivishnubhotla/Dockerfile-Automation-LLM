Automate Dockerfile Generation Using Local LLMs

Project Overview

This project automates Dockerfile generation using a locally hosted Large Language Model (LLM).

A Python automation script reads application files and sends their contents to a locally running AI model through the Ollama REST API. The AI model analyzes the application and generates a suitable Dockerfile.

The generated Dockerfile is automatically saved in the project directory. Docker is then used to build an image and run the Flask application inside a container.

Project Objectives

* Automate Dockerfile generation using AI.
* Integrate Python with a locally hosted LLM.
* Communicate with Ollama through its REST API.
* Generate and save Dockerfiles automatically.
* Build Docker images and run containers.
* Test a Flask application inside a Docker container.

Technologies Used

* Python 3.12
* Ollama
* Qwen2.5-Coder 3B
* Docker
* Flask
* REST API

Project Architecture

The project follows this workflow:

1. Flask application files (app.py and requirements.txt).
2. Python automation script reads the application files.
3. Python prepares a prompt containing application details.
4. Ollama REST API receives the prompt.
5. Qwen2.5-Coder 3B generates Dockerfile content.
6. Python saves the generated Dockerfile.
7. Docker builds an image using the Dockerfile.
8. Docker runs the Flask application inside a container.
9. The application is tested through a web browser.

Project Structure

Dockerfile-Automation-LLM/
│
├── app.py
├── requirements.txt
├── generate_dockerfile.py
├── Dockerfile
├── README.md
└── screenshots/
    ├── 01-dockerfile-generation.png
    ├── 02-docker-image-build.png
    ├── 03-running-container.png
    └── 04-flask-application-running.png

Implementation Steps

1. Install Ollama

Download and install Ollama:

https://ollama.com/

2. Download the AI Model

ollama pull qwen2.5-coder:3b

3. Install Python Dependencies

py -m pip install requests flask

4. Generate the Dockerfile

Make sure Ollama is running, then execute:

py generate_dockerfile.py

The Python script reads the application files, sends the prompt to Ollama, receives the generated Dockerfile, and saves it in the project directory.

5. Build the Docker Image

Make sure Docker Desktop is running.

docker build -t dockerfile-automation-llm .

6. Run the Docker Container

docker run -d -p 5000:5000 --name my-flask-container dockerfile-automation-llm

If the container already exists, start it using:

docker start my-flask-container

7. Verify the Running Container

docker ps

8. Test the Application

Open the browser and visit:

http://localhost:5000

Expected output:

Hello! My Dockerfile Automation Project is Working!

Dockerfile

The generated Dockerfile:

FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]

Project Screenshots

1. Dockerfile Generation

2. Docker Image Build

3. Running Docker Container

4. Flask Application Running

Key Learnings

* Python scripting and automation.
* Local Large Language Model integration.
* Ollama REST API communication.
* Prompt engineering fundamentals.
* Dockerfile generation.
* Docker image building.
* Docker container execution.
* Flask application containerization.
* Troubleshooting Docker build and container issues.

Future Enhancements

* Add automated Dockerfile validation.
* Support multiple programming languages.
* Automate Docker image building through Python.
* Integrate Jenkins CI/CD pipelines.
* Add automated testing and error handling.

Author

Developed as a hands-on AI-powered DevOps automation project.