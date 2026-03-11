# Rule-Based Chatbot with Web Frontend and Docker Deployment

A simple rule-based chatbot with a modern web interface and containerized deployment using Docker.

## Features

- 🤖 Rule-based conversation system
- 🌐 Modern web interface with real-time chat
- 🐳 Docker containerization for easy deployment
- 📱 Responsive design that works on desktop and mobile

## Quick Start

### Option 1: Run with Docker Compose (Recommended)

1. Make sure you have Docker and Docker Compose installed
2. Clone or navigate to the project directory
3. Run the following command:

```bash
docker-compose up --build
```

4. Open your browser and go to `http://localhost:5000`

### Option 2: Run Locally (Development)

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Run the Flask application:
```bash
python chatbot.py
```

3. Open your browser and go to `http://localhost:5000`

## Project Structure

```
.
├── chatbot.py          # Main Flask application with chatbot logic
├── requirements.txt    # Python dependencies
├── Dockerfile         # Docker container configuration
├── docker-compose.yml # Docker Compose setup
└── README.md          # This file
```

## API Endpoints

- `GET /` - Serves the web interface
- `POST /chat` - Chat API endpoint
  - Request: `{"message": "Hello"}`
  - Response: `{"response": "Hello! How can I help you?"}`

## Chatbot Rules

The chatbot responds to various patterns including:
- Greetings (hi, hello, hey)
- Personal questions (how are you, what's your name)
- Emotional statements (I feel, I like, I hate)
- General knowledge questions
- And many more...

## Deployment

### Production Deployment

For production deployment, you can:

1. Build the Docker image:
```bash
docker build -t chatbot .
```

2. Run the container:
```bash
docker run -p 5000:5000 chatbot
```

### Environment Variables

- `FLASK_ENV` - Set to `production` for production deployment

## Technologies Used

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Containerization**: Docker & Docker Compose
- **Styling**: Modern CSS with gradients and animations

## License

This project is open source and available under the MIT License.