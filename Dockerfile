# Use Python 3.13 slim image as base
FROM python:3.13-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install system dependencies
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential \
        sqlite3 \
        curl procps \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 5000

# Create a script to initialize the database and add admin user if they don't exist
RUN echo '#!/bin/bash\n\
if [ ! -f database.db ]; then\n\
    echo "Initializing database..."\n\
    python init_db.py\n\
    echo "Adding admin user..."\n\
    python add_admin_user.py\n\
fi\n\
echo "Starting application..."\n\
python app.py\n' > start.sh && chmod +x start.sh

# Run the start script
CMD ["./start.sh"]