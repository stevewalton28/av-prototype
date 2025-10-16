# Apply for an Automated Vehicle Permit

A Flask application for applying for automated vehicle permits, built using the GOV.UK Design System.

## Prerequisites

- Python 3.11 or higher
- Node.js 20.x or higher
- Docker and Docker Compose (optional)

## Development Setup

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

3. Run the application:
   ```bash
   python app.py
   ```

   Or using Flask CLI:
   ```bash
   flask run
   ```

## Docker Setup

1. Build and run using Docker Compose:
   ```bash
   docker-compose up --build
   ```

2. Access the application at http://localhost:8000

## Project Structure

```
.
├── app.py              # Flask application entry point
├── requirements.txt    # Python dependencies
├── package.json       # Node.js dependencies (GOV.UK Frontend)
├── static/            # Static files
└── templates/         # Jinja2 templates
    ├── base.html     # Base template with GOV.UK Design System
    └── main/         # Main application templates
```

## Contributing

1. Create a new branch for your feature
2. Make your changes
3. Submit a pull request

## License

[MIT License](LICENSE)
