# Flask Survey Application

## Overview
A Flask-based web survey application with conditional question logic and real-time response aggregation. This application presents users with 17 questions (including conditional sub-questions) and tracks response counts for each answer choice.

## Project Status
**Status**: Complete and Running  
**Last Updated**: November 26, 2025

## Features
- Multi-question survey form with 17 questions
- Dynamic conditional question display based on user responses:
  - q7_1 appears when q7 = 1 or 2
  - q7_2 appears when q7 = 4 or 5
  - q8_1 appears when q8 = 2
  - q9_1 appears when q9 = 1 or 2
  - q9_2 appears when q9 = 4 or 5
- JavaScript-based form validation with automatic clearing of hidden conditional answers
- In-memory response aggregation tracking answer counts
- Clean Korean-language interface with professional styling
- Results display page showing response distribution

## Project Architecture

### Structure
```
.
├── app.py                    # Main Flask application
├── templates/
│   └── survey.html          # Survey form template with conditional logic
├── .gitignore               # Python gitignore
└── replit.md               # Project documentation
```

### Technical Stack
- **Backend**: Flask 3.1.2 (Python 3.11)
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **Templating**: Jinja2 (included with Flask)
- **Server**: Flask development server (port 5000)

### Key Components

#### app.py
- Main Flask application with route handling
- Question configuration (questions_choices dictionary)
- In-memory response aggregation
- Results display functionality
- Configured to run on 0.0.0.0:5000 for Replit environment

#### templates/survey.html
- Responsive survey form with styled question blocks
- Conditional question sections (hidden by default)
- JavaScript toggle logic that shows/hides conditional questions based on parent answers
- Auto-clearing of hidden conditional answers to prevent stale data submission
- Professional CSS styling with highlighted conditional sections

## Recent Changes
- **2025-11-26**: Initial implementation of Flask survey application
- **2025-11-26**: Fixed critical issue where hidden conditional questions could submit stale values by adding clearRadioButtons function

## Running the Application
The application runs automatically via the configured workflow:
- Command: `python app.py`
- Port: 5000 (exposed as webview)
- Access via the Replit webview panel

## Future Enhancements
- Add persistent data storage with database integration
- Implement admin dashboard with analytics and charts
- Add CSV/Excel export functionality for survey results
- Create response filtering and date-range analysis
- Add actual question text and choice labels (currently placeholders)
- Implement production-ready WSGI server (e.g., Gunicorn)
