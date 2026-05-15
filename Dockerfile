# Step 1: Use official lightweight Python image
FROM python:3.10-slim

# Step 2: Set working directory inside container
WORKDIR /app

# Step 3: Copy requirements first (for Docker layer caching)
COPY requirements.txt .

# Step 4: Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Copy all project files into the container
COPY . .

# Step 6: Expose port 5000 (Flask default)
EXPOSE 5000

# Step 7: Command to run the app when container starts
CMD ["python", "app.py"]
