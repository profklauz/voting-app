# Voting Application

A simple web-based voting application built with Python Flask that allows users to create polls and vote on them. The application includes user authentication, poll creation, and voting functionality.

## Features

- User registration and authentication
- Create polls with multiple options
- Set expiration dates for polls
- One vote per user per poll
- View poll results
- Responsive design

## Prerequisites

- Python 3.8+
- pip (Python package manager)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd voting_app
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up the environment variables:
   - Create a `.env` file in the project root
   - Add the following variables:
     ```
     FLASK_APP=app.py
     FLASK_ENV=development
     SECRET_KEY=your-secret-key-here
     DATABASE_URL=sqlite:///app.db
     ```

## Database Setup

1. Initialize the database:
   ```bash
   flask shell
   ```

2. In the Flask shell, run:
   ```python
   from app import create_app
   from models import db
   app = create_app()
   with app.app_context():
       db.create_all()
       exit()
   ```

## Running the Application

1. Start the development server:
   ```bash
   flask run
   ```

2. Open your web browser and navigate to:
   ```
   http://127.0.0.1:5000
   ```

## Usage

1. **Register** a new account or **Login** if you already have one
2. Click on **Create New Poll** to create a new poll
3. Enter your question, options, and set an expiration date
4. Share the poll link with others to collect votes
5. View poll results in real-time

## Project Structure

```
voting_app/
├── static/           # Static files (CSS, JS, images)
├── templates/        # HTML templates
├── .env              # Environment variables
├── app.py            # Application factory
├── auth.py           # Authentication routes
├── config.py         # Configuration settings
├── database.py       # Database initialization
├── forms.py          # WTForms definitions
├── models.py         # Database models
├── requirements.txt  # Project dependencies
└── routes.py         # Application routes
```

## Dependencies

- Flask
- Flask-SQLAlchemy
- Flask-Login
- Flask-WTF
- python-dotenv
- email-validator

## License

This project is open-source and available under the [MIT License](LICENSE).
