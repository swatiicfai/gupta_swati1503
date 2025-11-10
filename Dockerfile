FROM python:3.11-slim

# Set the working directory in the container
WORKDIR /app

# Copy requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY . .

# Run the application on container start
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
