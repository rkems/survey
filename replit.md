# Flask Survey Application

## Overview
A Flask-based web survey application with page-by-page question flow, keyboard navigation, conditional question logic, and real-time response aggregation. This application presents users with 17 questions (including conditional sub-questions) one at a time and tracks response counts for each answer choice.

## Project Status
**Status**: Complete and Running  
**Last Updated**: November 26, 2025

## Features
- **Page-by-page survey flow**: Each question appears on its own page
- **Keyboard navigation**: Press number keys (1-9) to select, Enter to submit
- **Undo/Back button**: Return to previous question and change your answer
- **Progress indicator**: Shows current position (e.g., "7 / 17") with progress bar
- **Dynamic conditional questions** based on user responses:
  - q7_1 appears when q7 = 1 or 2
  - q7_2 appears when q7 = 4 or 5
  - q8_1 appears when q8 = 2
  - q9_1 appears when q9 = 1 or 2
  - q9_2 appears when q9 = 4 or 5
- **Session-based answer tracking**: Answers preserved across pages
- **In-memory response aggregation**: Counts answers for each choice
- **Clean Korean-language interface** with professional styling

## Project Architecture

### Structure
```
.
├── app.py                    # Main Flask application with routing and session logic
├── templates/
│   ├── question.html        # Single question page with keyboard input
│   └── results.html         # Survey results display
├── .gitignore               # Python gitignore
└── replit.md               # Project documentation
```

### Technical Stack
- **Backend**: Flask 3.1.2 (Python 3.11)
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **Session**: Flask session for answer tracking
- **Templating**: Jinja2 (included with Flask)
- **Server**: Flask development server (port 5000)

### Key Components

#### app.py
- Session management for tracking answers and current question
- `get_next_question()`: Determines next question including conditional branches
- `get_prev_question()`: Determines previous question for undo functionality
- Routes: `/` (start), `/question` (main flow), `/submit`, `/results`
- In-memory results aggregation

#### templates/question.html
- Single question display with numbered choice buttons
- Keyboard event handling (number keys + Enter for submission)
- Back button and Backspace/Escape for returning to previous question
- Progress bar and question counter
- Responsive design with clean styling

#### templates/results.html
- Displays aggregated response counts per question
- Distinguishes conditional questions with different styling
- Restart button to begin new survey

## How to Use
1. Start at the first question
2. Click a choice button OR press the corresponding number key (1-5, etc.)
3. Press Enter to submit (if using keyboard) or click submits automatically
4. Use "이전으로" button or Backspace/Escape to go back
5. Complete all questions to see aggregated results

## Recent Changes
- **2025-11-26**: Redesigned to page-by-page question flow
- **2025-11-26**: Added keyboard navigation (number + Enter)
- **2025-11-26**: Added undo/back button functionality
- **2025-11-26**: Implemented session-based answer tracking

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
