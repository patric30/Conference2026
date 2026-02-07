# Cloud Summit 2026

A 1-day technical conference informational site for **Cloud Summit 2026**, focused on Google Cloud Technologies.

## Features

- **Schedule View:** Interactive timeline of all 8 talks.
- **Search & Filter:** Find talks by title, speaker, or category (e.g., AI/ML, Security).
- **Responsive Design:** Modern dark theme optimized for mobile and desktop.
- **Speaker Profiles:** LinkedIn integration for speakers.

## Tech Stack

- **Backend:** Python (Flask)
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Styling:** Custom CSS (Dark Mode), FontAwesome Icons
- **Deployment:** Docker & Docker Compose

## Quick Start (with Docker)

This is the recommended way to run the application on your **IONOS VPS** or locally.

1.  **Clone the repository** (or copy the files to your server).

2.  **Build and Run with Docker Compose:**
    ```bash
    docker-compose up -d --build
    ```

3.  **Access the Application:**
    Open `http://<your-server-ip>:5000` or `http://localhost:5000`.

## Manual Setup (Without Docker)

1.  **Create a Virtual Environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Application:**
    ```bash
    python app.py
    ```

## Project Structure

- `app.py`: Main Flask application.
- `Dockerfile`: Instructions to build the Docker image.
- `docker-compose.yml`: Configuration to run the container easily.
- `requirements.txt`: Python dependencies.
- `templates/` & `static/`: Frontend code.
