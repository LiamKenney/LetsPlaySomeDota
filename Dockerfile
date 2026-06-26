# Use official Python runtime as base image
FROM python:3.14-slim

# Install pipenv
RUN pip install pipenv

# Set working directory in container
WORKDIR /app

# Copy Pipfile and Pipfile.lock
COPY Pipfile Pipfile.lock ./

# Install dependencies
RUN pipenv install --deploy --system

# Copy the rest of the application
COPY . .

# Run the bot
CMD ["python", "main.py"]
