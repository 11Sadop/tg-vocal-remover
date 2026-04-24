FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    ffmpeg \
    libmagic1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the code
COPY . .

# Create temp directory with full permissions
RUN mkdir -p /app/temp && chmod 777 /app/temp

# Set environment variables for better performance
ENV PYTHONUNBUFFERED=1
ENV ONNXRUNTIME_PROVIDER=CPUExecutionProvider

# The bot doesn't need to expose a port, but Hugging Face might expect something.
# We'll just run the bot.
CMD ["python", "bot.py"]
