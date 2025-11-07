# Use official Python runtime as base image
FROM python:3.13-slim

# Set the working directory in the container
WORKDIR /app

# Copy the main.py.py script into the container
COPY main.py .

# Install any Python dependencies (if requirements.txt exists)
# Uncomment the following lines if you have a requirements.txt
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# Set the default command to run the script
CMD ["python", "main.py"]