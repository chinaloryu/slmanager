# Short Link Management System

A Flask-based web application for managing short links with user authentication and SQLite database storage.

## Features

- User registration and authentication
- Create, read, update, and delete short links
- Each short link includes:
  - Short code for the URL
  - Original URL
  - Description (optional)
  - Verification code
- Secure password storage using hashing
- Bilingual support (Chinese and English)

## Setup Instructions

1. **Create and activate virtual environment:**
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the database:**
   ```bash
   python init_db.py
   ```

4. **Add admin user:**
   ```bash
   python add_admin_user.py
   ```

5. **Run the application:**
   ```bash
   python app.py
   ```

6. **Access the application:**
   Open your browser and go to `http://127.0.0.1:5000`

## Docker Deployment

This application can be easily deployed using Docker.

### Building the Docker Image

1. **Build the Docker image:**
   ```bash
   docker build -t shortlinkmanager .
   ```

2. **Run the container:**
   ```bash
   docker run -d -p 5000:5000 --name shortlinkmanager shortlinkmanager
   ```

### Using Docker Compose

1. **Start the application:**
   ```bash
   docker-compose up -d
   ```

2. **Stop the application:**
   ```bash
   docker-compose down
   ```

### Data Persistence

The application uses SQLite for data storage. When running in Docker, the database file (`database.db`) is persisted:
- With direct Docker run: Use a volume mount to persist data
- With Docker Compose: The database file is mounted to the host

## Publishing to Container Registry

### Publishing to Docker Hub

1. **Tag the image:**
   ```bash
   docker tag shortlinkmanager your-dockerhub-username/shortlinkmanager:latest
   ```

2. **Login to Docker Hub:**
   ```bash
   docker login
   ```

3. **Push the image:**
   ```bash
   docker push your-dockerhub-username/shortlinkmanager:latest
   ```

### Publishing to GitHub Container Registry (GHCR)

1. **Tag the image:**
   ```bash
   docker tag shortlinkmanager ghcr.io/your-github-username/shortlinkmanager:latest
   ```

2. **Login to GHCR:**
   ```bash
   echo $CR_PAT | docker login ghcr.io -u your-github-username --password-stdin
   ```

3. **Push the image:**
   ```bash
   docker push ghcr.io/your-github-username/shortlinkmanager:latest
   ```

## Project Structure

- `app.py` - Main Flask application
- `database.py` - Database operations
- `init_db.py` - Database initialization script
- `schema.sql` - Database schema
- `requirements.txt` - Python dependencies
- `README.md` - Project documentation
- `Dockerfile` - Docker configuration
- `docker-compose.yml` - Docker Compose configuration
- `templates/` - HTML templates
- `static/` - CSS and other static files
- `translations/` - Language translation files
- `database.db` - SQLite database (created after initialization)

## Technologies Used

- Python 3
- Flask web framework
- SQLite database
- HTML/CSS for frontend
- Flask-Babel for internationalization

## Default Admin User

An admin user is automatically created:
- Username: loryu
- Password: Test#202510