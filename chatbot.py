import re
import random
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# Rule list (pattern, responses)
rules = [
    (r'hi|hello|hey', ["Hello!", "Hi there!", "Hey! How can I help you?"]),
    (r'how are you', ["I am just a program, but I'm doing well!", "All systems running smoothly!"]),
    (r'what is your name', ["I am a rule-based chatbot.", "You can call me ChatBot."]),
    (r'who created you', ["I was created by a Python programmer.", "A student made me using Python."]),
    (r'what can you do', ["I can chat with you using predefined rules."]),
    (r'help', ["Sure! Ask me anything and I will try to answer."]),
    (r'bye', ["Goodbye!", "See you later!", "Bye! Have a nice day."]),
    (r'thank you|thanks', ["You're welcome!", "Glad I could help."]),
    (r'sorry', ["No problem.", "That's okay."]),
    (r'yes', ["Alright.", "Okay.", "Good."]),
    (r'no', ["Why not?", "Alright then."]),
    (r'i am (.*)', ["Why are you %1?", "How long have you been %1?"]),
    (r'i feel (.*)', ["Why do you feel %1?", "What makes you feel %1?"]),
    (r'i like (.*)', ["Why do you like %1?", "What is special about %1?"]),
    (r'i hate (.*)', ["Why do you hate %1?", "What happened with %1?"]),
    (r'i want (.*)', ["Why do you want %1?", "What would you do if you got %1?"]),
    (r'i need (.*)', ["Why do you need %1?", "Would it really help you?"]),
    (r'because (.*)', ["Is that the real reason?", "Are there other reasons?"]),
    (r'what is (.*)', ["Why do you ask about %1?", "What do you think %1 is?"]),
    (r'who is (.*)', ["Why are you asking about %1?", "What do you know about %1?"]),
    (r'where is (.*)', ["Why do you want to know where %1 is?"]),
    (r'when (.*)', ["Time is a tricky concept.", "Why are you asking about time?"]),
    (r'why (.*)', ["Why do you think?", "That's an interesting question."]),
    (r'can you (.*)', ["I might be able to %1.", "What makes you think I can %1?"]),
    (r'could you (.*)', ["Maybe I could %1.", "Why do you ask if I could %1?"]),
    (r'do you like (.*)', ["I don't have preferences like humans."]),
    (r'do you know (.*)', ["I may know something about %1.", "Tell me more about %1."]),
    (r'what time', ["I do not have a clock but time is always moving."]),
    (r'what day', ["Every day is a good day to chat!"]),
    (r'weather', ["Weather depends on your location."]),
    (r'python', ["Python is a powerful programming language."]),
    (r'ai', ["Artificial Intelligence is fascinating!"]),
    (r'machine learning', ["Machine learning allows computers to learn from data."]),
    (r'data', ["Data is the fuel of modern technology."]),
    (r'computer', ["Computers process information very quickly."]),
    (r'programming', ["Programming is the art of telling computers what to do."]),
    (r'netlogo', ["NetLogo is often used for agent-based modeling."]),
    (r'agent', ["Agents interact with each other in simulations."]),
    (r'disease', ["Disease spread models are interesting in simulations."]),
    (r'university', ["University life can be challenging but rewarding."]),
    (r'study', ["Studying regularly helps understanding concepts better."]),
    (r'exam', ["Exams can be stressful but preparation helps."]),
    (r'project', ["Projects help you apply theoretical knowledge."]),
    (r'friend', ["Friends make life better."]),
    (r'family', ["Family is important for support."]),
    (r'cat', ["Cats are adorable animals!"]),
    (r'dog', ["Dogs are loyal companions."]),
    (r'food', ["Food gives us energy."]),
    (r'music', ["Music can change your mood instantly."]),
    (r'movie', ["Movies are a great source of entertainment."]),
    (r'game', ["Games can be fun and relaxing."]),
]

# Function to generate response
def chatbot_response(user_input):
    for pattern, responses in rules:
        match = re.search(pattern, user_input.lower())
        if match:
            response = random.choice(responses)
            if "%1" in response and match.groups():
                response = response.replace("%1", match.group(1))
            return response
    return "I'm not sure I understand. Can you explain more?"

# HTML template for the frontend
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Rule-Based Chatbot</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }
        .chat-container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            width: 90%;
            max-width: 500px;
            height: 600px;
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }
        .chat-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            text-align: center;
            font-size: 1.2em;
            font-weight: bold;
        }
        .chat-messages {
            flex: 1;
            padding: 20px;
            overflow-y: auto;
            background: #f8f9fa;
        }
        .message {
            margin-bottom: 15px;
            padding: 12px 16px;
            border-radius: 18px;
            max-width: 70%;
            word-wrap: break-word;
        }
        .message.user {
            background: #007bff;
            color: white;
            margin-left: auto;
            text-align: right;
        }
        .message.bot {
            background: #e9ecef;
            color: #333;
            margin-right: auto;
        }
        .chat-input {
            padding: 20px;
            background: white;
            border-top: 1px solid #dee2e6;
            display: flex;
            gap: 10px;
        }
        .chat-input input {
            flex: 1;
            padding: 12px 16px;
            border: 2px solid #dee2e6;
            border-radius: 25px;
            outline: none;
            font-size: 16px;
        }
        .chat-input input:focus {
            border-color: #667eea;
        }
        .chat-input button {
            padding: 12px 24px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 25px;
            cursor: pointer;
            font-size: 16px;
            font-weight: bold;
            transition: transform 0.2s;
        }
        .chat-input button:hover {
            transform: translateY(-2px);
        }
        .typing {
            display: none;
            font-style: italic;
            color: #666;
            padding: 10px;
        }
    </style>
</head>
<body>
    <div class="chat-container">
        <div class="chat-header">
            🤖 Rule-Based Chatbot
        </div>
        <div class="chat-messages" id="chatMessages">
            <div class="message bot">Hello! I'm a rule-based chatbot. How can I help you today?</div>
        </div>
        <div class="typing" id="typing">Bot is typing...</div>
        <div class="chat-input">
            <input type="text" id="messageInput" placeholder="Type your message..." onkeypress="handleKeyPress(event)">
            <button onclick="sendMessage()">Send</button>
        </div>
    </div>

    <script>
        const chatMessages = document.getElementById('chatMessages');
        const messageInput = document.getElementById('messageInput');
        const typing = document.getElementById('typing');

        function addMessage(content, isUser = false) {
            const messageDiv = document.createElement('div');
            messageDiv.className = `message ${isUser ? 'user' : 'bot'}`;
            messageDiv.textContent = content;
            chatMessages.appendChild(messageDiv);
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }

        function showTyping() {
            typing.style.display = 'block';
        }

        function hideTyping() {
            typing.style.display = 'none';
        }

        function sendMessage() {
            const message = messageInput.value.trim();
            if (!message) return;

            addMessage(message, true);
            messageInput.value = '';

            showTyping();

            fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message: message }),
            })
            .then(response => response.json())
            .then(data => {
                hideTyping();
                addMessage(data.response);
            })
            .catch(error => {
                hideTyping();
                addMessage('Sorry, something went wrong. Please try again.');
                console.error('Error:', error);
            });
        }

        function handleKeyPress(event) {
            if (event.key === 'Enter') {
                sendMessage();
            }
        }

        // Focus on input when page loads
        window.addEventListener('load', () => {
            messageInput.focus();
        });
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()

        if not user_message:
            return jsonify({'response': 'Please type a message!'})

        response = chatbot_response(user_message)
        return jsonify({'response': response})

    except Exception as e:
        return jsonify({'response': 'Sorry, I encountered an error. Please try again.'}), 500

if __name__ == '__main__':
    print("Starting Flask chatbot server...")
    print("Access the chatbot at: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)