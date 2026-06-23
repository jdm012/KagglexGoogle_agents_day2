# BigQuery Release Notes Viewer

This project is a Flask-based web application that fetches, parses, and visualizes the official Google Cloud BigQuery Release Notes XML feed. It converts the raw Atom feed into a clean, modern interactive dashboard and exposes a structured JSON API.

This project was built as part of the **Kaggle & Google 5 Days of AI Agents** program.

## 🚀 Features

* **Live Feed Parsing**: Fetches the latest release notes directly from the official Google Cloud feed.
* **Structured Data**: Splits release entries into individual update items categorized by type (e.g., Features, Deprecations, Bug Fixes).
* **Modern Web Interface**: A clean, responsive UI to browse, filter, and read release notes.
* **JSON API Endpoint**: Exposes a structured API endpoint for integration with other tools (like Slack bots, Discord webhooks, or dashboards).

## 🛠️ Project Structure

```text
├── static/
│   └── style.css       # Custom styling for the dashboard
├── templates/
│   └── index.html      # Main HTML template for the user interface
├── app.py              # Flask server and XML feed parsing logic
├── .gitignore          # Git ignore rules
└── README.md           # Project documentation
```

## ⚙️ Setup and Installation

### 1. Prerequisites
Ensure you have **Python 3.7+** installed.

### 2. Clone the Repository
```bash
git clone https://github.com/jdm012/KagglexGoogle_agents_day2.git
cd KagglexGoogle_agents_day2
```

### 3. Create a Virtual Environment (Optional but recommended)
```bash
python -m venv venv
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On macOS/Linux:
source venv/bin/activate
```

### 4. Install Dependencies
This project uses **Flask**. Install it using pip:
```bash
pip install Flask
```

## 🏃 Running the Application

Start the Flask server by running:
```bash
python app.py
```

By default, the server will start at `http://127.0.0.1:5000/`.

## 📡 API Endpoints

### 1. Dashboard Web UI
* **URL**: `/`
* **Method**: `GET`
* **Description**: Renders the frontend interface displaying the release notes.

### 2. Releases JSON API
* **URL**: `/api/releases`
* **Method**: `GET`
* **Response Format**:
  ```json
  {
    "status": "success",
    "data": [
      {
        "date": "June 18, 2026",
        "updated": "2026-06-18T12:00:00Z",
        "link": "https://cloud.google.com/bigquery/docs/release-notes",
        "items": [
          {
            "type": "Feature",
            "html": "<p>Description of the feature...</p>",
            "plain_text": "Description of the feature..."
          }
        ]
      }
    ]
  }
  ```
