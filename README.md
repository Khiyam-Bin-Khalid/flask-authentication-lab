
# Flask API with Basic Authentication

A learning project demonstrating a Flask application protected by HTTP Basic Authentication.

## Features

- HTTP Basic Authentication
- Credentials stored in environment variables
- Protected API endpoints
- JSON records response
- Git version control

## Requirements

- Python 3
- Flask
- Git

## Endpoints

| Endpoint | Description |
|---|---|
| / | Welcome message (protected) |
| /records | Display JSON records (protected) |
| /status | Authentication status (protected) |

## Run the Application

### 1. Activate virtual environment

```bash
source venv/bin/activate
```

### 2. Set environment variables

```bash
export APP_USERNAME="your_username"
export APP_PASSWORD="your_password"
```

### 3. Start Flask

```bash
python lab7_app.py
```

### 4. Open the application

```text
http://PUBLIC_IP:5000/
```

Replace PUBLIC_IP with your EC2 public IP address.

## Security

- Credentials are stored in environment variables.
- Passwords are not hard-coded in Python files.
- The .env and venv/ files should not be uploaded to GitHub.
- Use HTTPS for real applications.
