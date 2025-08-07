Logging Test App (Dockerized)
=============================

This project is a simple Python logging tool using python-json-logger, containerized with Docker.

Project Structure
-----------------
loggingTest/
├── Dockerfile
├── log_generator.py
├── requirements.txt
└── README.txt

Getting Started
---------------

Follow the steps below to build and run the Docker container for this app.

Prerequisites
-------------
- Docker installed on your machine. You can download it from: https://www.docker.com/products/docker-desktop

Build the Docker Image
----------------------

1. Open a terminal in the "loggingTest/" directory (where your Dockerfile is located).
2. Run the following command to build the Docker image:

   docker build -t logging-test-app .

Run the Docker Container
------------------------

To run the container, use:

   docker run --rm logging-test-app

This will execute "log_generator.py" inside the container and output logs to the console.

Development Notes
-----------------

If you make changes to the code and want to see the updates:

1. Rebuild the Docker image:

   docker build -t logging-test-app .

2. Run the container again:

   docker run --rm logging-test-app

Requirements
------------

Make sure your "requirements.txt" file includes the following line:

   python-json-logger

If not, you can regenerate it from your local environment with:

   pip freeze > requirements.txt

License
-------

This project is open for educational and development use.
