# Use Python 3.9 slim image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY chatbot.py .

# Expose port 5000
EXPOSE 5000

# Run the application
CMD ["python", "chatbot.py"]