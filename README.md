
# Flask API with Basic Authentication

A learning project demonstrating a Flask application protected by HTTP Basic Authentication.

## Features

- Protects the /records endpoint.
- Uses HTTP Basic Authentication.
- Loads credentials from environment variables.
- Returns records in JSON format.
- Uses Git for version control.

## Requirements

- Python 3
- Flask

## Installation

Activate the Python virtual environment:

    source venv/bin/activate

Install Flask:

    pip install Flask

## Configuration

Set the application credentials as environment variables:

    export APP_USERNAME="student"
    export APP_PASSWORD="your-lab-password"

## Run

Start the application:

    python lab7_app.py

## Endpoint

    http://YOUR_PUBLIC_IP:5000/records

The /records endpoint requires valid Basic Authentication credentials.

## Security

Do not store passwords, API keys, or other secrets in source code or upload them to GitHub.
