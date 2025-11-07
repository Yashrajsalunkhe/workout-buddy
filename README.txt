================================================================================
                           WORKOUT BUDDY APPLICATION
                     Step-by-Step Setup Guide for Windows
================================================================================

TABLE OF CONTENTS
-----------------
1. Project Overview
2. Prerequisites
3. Installation Steps
4. Configuration
5. Running the Application
6. Using the Application
7. Troubleshooting
8. API Documentation

================================================================================
1. PROJECT OVERVIEW
================================================================================

Workout Buddy is a web-based fitness tracking application inspired by MuscleWiki.
It allows users to:
  - Browse exercises by muscle groups
  - View detailed exercise instructions with video demonstrations
  - Create custom workout routines
  - Log workout sessions
  - Track fitness progress
  - Search exercises by name or description
  - Access admin panel to add new exercises

Technology Stack:
  - Backend: Python Flask
  - Database: SQLite
  - Frontend: HTML, CSS (Bootstrap), JavaScript

================================================================================
2. PREREQUISITES
================================================================================

Before you begin, ensure you have the following installed on your Windows PC:

A. Python 3.8 or higher
   - Download from: https://www.python.org/downloads/
   - During installation, CHECK the box "Add Python to PATH"
   - Verify installation by opening Command Prompt and typing:
     python --version

B. pip (Python Package Manager)
   - Usually comes with Python installation
   - Verify by opening Command Prompt and typing:
     pip --version

C. Text Editor (Optional but recommended)
   - VS Code: https://code.visualstudio.com/
   - Notepad++: https://notepad-plus-plus.org/
   - Or use Windows Notepad

D. Git (Optional - for version control)
   - Download from: https://git-scm.com/download/win

================================================================================
3. INSTALLATION STEPS
================================================================================

STEP 1: Download/Extract the Project
-------------------------------------
Option A: If you have the ZIP file
  1. Extract the Workout-buddy folder to your desired location
     Example: C:\Projects\Workout-buddy

Option B: If using Git
  1. Open Command Prompt
  2. Navigate to your projects folder:
     cd C:\Projects
  3. Clone the repository:
     git clone [repository-url]
  4. Navigate into the project:
     cd Workout-buddy


STEP 2: Navigate to Project Directory
--------------------------------------
1. Open Command Prompt (Press Windows Key + R, type "cmd", press Enter)
2. Navigate to your project folder:
   cd C:\Path\To\Your\Workout-buddy
   
   Example:
   cd C:\Users\YourName\Downloads\Workout-buddy


STEP 3: Create a Virtual Environment
-------------------------------------
1. In the Command Prompt, run:
   python -m venv venv

2. This creates a "venv" folder containing an isolated Python environment

3. Wait for the process to complete (may take 1-2 minutes)


STEP 4: Activate the Virtual Environment
-----------------------------------------
1. Run the following command:
   venv\Scripts\activate

2. You should see (venv) appear at the beginning of your command line:
   (venv) C:\Path\To\Workout-buddy>

3. If you get a permission error, try this instead:
   venv\Scripts\activate.bat

4. If PowerShell execution policy error occurs, run PowerShell as Administrator:
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   Then try activating again


STEP 5: Install Required Packages
----------------------------------
1. With the virtual environment activated, run:
   pip install -r requirements.txt

2. This will install:
   - Flask (web framework)
   - Flask-SQLAlchemy (database toolkit)
   - python-dotenv (environment variable management)

3. Wait for all packages to download and install (may take 2-3 minutes)

4. Verify installation:
   pip list


STEP 6: Create Environment Configuration File
----------------------------------------------
1. Create a new file named ".env" in the project root folder

2. You can create it using Command Prompt:
   echo. > .env

3. Open the .env file with a text editor and add these lines:

   SECRET_KEY=your-secret-key-here-change-this-in-production
   ADMIN_PASSWORD=admin123

4. IMPORTANT: Change these values for security!
   - SECRET_KEY: Use a random string (at least 32 characters)
   - ADMIN_PASSWORD: Choose a strong password for admin access

5. Save and close the file

Example .env file content:
--------------------------
SECRET_KEY=my-super-secret-key-12345-change-me
ADMIN_PASSWORD=MyStrongPassword123!
--------------------------


STEP 7: Initialize the Database
--------------------------------
1. With virtual environment still activated, run:
   python app.py init-db

2. You should see: "Database initialized successfully!"

3. This creates a file named "workoutbuddy.db" in the instance folder


STEP 8: Seed the Database with Sample Data
-------------------------------------------
1. Run the following command:
   python app.py seed-db

2. You should see: "Database seeded successfully!"

3. This adds:
   - 3 muscle groups (Chest, Back, Arms)
   - 6 sample exercises
   - 1 demo user (username: demo, password: demo123)
   - 1 sample workout

================================================================================
4. CONFIGURATION
================================================================================

Database Configuration:
-----------------------
- Database Type: SQLite (file-based, no server needed)
- Database Location: instance/workoutbuddy.db
- Database is created automatically when you run init-db command

Environment Variables (.env file):
----------------------------------
SECRET_KEY          - Used for session encryption (REQUIRED)
ADMIN_PASSWORD      - Password to access admin panel (REQUIRED)

Port Configuration:
-------------------
- Default Port: 5000
- To change port, edit app.py and modify the last line:
  app.run(debug=True, port=8000)  # Change 5000 to 8000 or any port

================================================================================
5. RUNNING THE APPLICATION
================================================================================

STEP 1: Start the Application
------------------------------
1. Make sure your virtual environment is activated:
   (venv) should be visible in your command prompt

2. If not activated, run:
   venv\Scripts\activate

3. Start the Flask server:
   python app.py

4. You should see output like:
   * Serving Flask app 'app'
   * Debug mode: on
   * Running on http://127.0.0.1:5000
   * Press CTRL+C to quit


STEP 2: Access the Application
-------------------------------
1. Open your web browser (Chrome, Firefox, Edge, etc.)

2. Navigate to one of these URLs:
   http://localhost:5000
   OR
   http://127.0.0.1:5000

3. You should see the Workout Buddy home page with muscle groups


STEP 3: Stop the Application
-----------------------------
1. Go back to Command Prompt

2. Press CTRL + C to stop the server

3. To deactivate virtual environment:
   deactivate

================================================================================
6. USING THE APPLICATION
================================================================================

User Features:
--------------

A. Browse Exercises
   1. From home page, click on a muscle group
   2. View all exercises for that muscle
   3. Click on an exercise to see details, instructions, and video

B. Search Exercises
   1. Use the search bar at the top
   2. Enter exercise name or keyword
   3. View matching results

C. User Registration
   1. Click "Register" in navigation
   2. Enter username and password
   3. Click "Register" button
   4. You'll be automatically logged in

D. User Login
   1. Click "Login" in navigation
   2. Enter your credentials
   3. Click "Login" button

E. Create Custom Workouts
   1. Login to your account
   2. Navigate to "Workouts" page
   3. Click "Create New Workout"
   4. Enter workout name and description
   5. Select exercises (comma-separated IDs)
   6. Click "Create"

F. Log Workout Sessions
   1. Go to "Workouts" page
   2. Click "Log" on a workout
   3. Enter duration and notes
   4. Click "Log Workout"

G. View Workout History
   1. Login to your account
   2. Click "Logs" in navigation
   3. View all your workout logs with dates


Admin Features:
---------------

A. Admin Login
   1. Navigate to: http://localhost:5000/admin/login
   2. Enter the ADMIN_PASSWORD from your .env file
   3. Click "Login"

B. Add New Exercises
   1. After admin login, you'll see the "Add Exercise" form
   2. Fill in:
      - Exercise Name
      - Description
      - Step-by-step Instructions
      - YouTube Video URL (optional)
      - Image URL (optional)
      - Select Muscle Group
   3. Click "Add Exercise"

================================================================================
7. TROUBLESHOOTING
================================================================================

Problem: "python" command not recognized
Solution:
  - Ensure Python is installed
  - Check if Python is added to PATH
  - Try using "py" instead of "python"
  - Reinstall Python with "Add to PATH" option checked


Problem: Virtual environment won't activate
Solution:
  - Use: venv\Scripts\activate.bat instead
  - Or run PowerShell as admin and execute:
    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser


Problem: Port 5000 already in use
Solution:
  - Check if another application is using port 5000
  - Kill the process or use a different port
  - Edit app.py, last line: app.run(debug=True, port=8080)


Problem: Database errors
Solution:
  - Delete the instance/workoutbuddy.db file
  - Run: python app.py init-db
  - Run: python app.py seed-db


Problem: Module not found errors
Solution:
  - Ensure virtual environment is activated
  - Reinstall packages: pip install -r requirements.txt
  - Check if you're in the correct directory


Problem: Cannot access application in browser
Solution:
  - Ensure Flask server is running (check Command Prompt)
  - Try http://127.0.0.1:5000 instead of localhost
  - Check if firewall is blocking port 5000
  - Clear browser cache and try again


Problem: Admin login not working
Solution:
  - Check .env file exists in project root
  - Verify ADMIN_PASSWORD is set correctly in .env
  - Make sure there are no spaces around the = sign
  - Restart the Flask application after changing .env


Problem: YouTube videos not displaying
Solution:
  - Videos may require proper embed URLs
  - Application converts regular YouTube URLs automatically
  - Check your internet connection
  - Try a different video URL

================================================================================
8. API DOCUMENTATION
================================================================================

The application provides a REST API for exercises:

Endpoint: /api/exercises
Method: GET
Response: JSON array of all exercises
Example: http://localhost:5000/api/exercises

Response Format:
[
  {
    "id": 1,
    "name": "Push-ups",
    "description": "Classic bodyweight chest exercise",
    "steps": "1. Start in plank position\n2. Lower body...",
    "video_url": "https://www.youtube.com/watch?v=...",
    "image_url": "https://images.unsplash.com/photo-...",
    "muscle_id": 1,
    "muscle_name": "Chest"
  },
  ...
]


Web Routes:
-----------
GET  /                           - Home page (muscle groups)
GET  /muscle/<muscle_id>         - Exercises for specific muscle
GET  /exercise/<exercise_id>     - Exercise details
GET  /search?q=<query>           - Search exercises
GET  /register                   - User registration page
POST /register                   - Create new user
GET  /login                      - User login page
POST /login                      - Authenticate user
GET  /logout                     - Logout user
GET  /workouts                   - List all workouts
GET  /workouts/create            - Create workout form
POST /workouts/create            - Save new workout
GET  /workouts/<id>/log          - Log workout form
POST /workouts/<id>/log          - Save workout log
GET  /logs                       - View workout history
GET  /admin/login                - Admin login page
POST /admin/login                - Authenticate admin
GET  /admin/add-exercise         - Add exercise form
POST /admin/add-exercise         - Create new exercise
GET  /api/exercises              - JSON API endpoint

================================================================================
ADDITIONAL NOTES
================================================================================

Project Structure:
------------------
Workout-buddy/
  ├── app.py                  - Main application file (routes, logic)
  ├── db.py                   - Database configuration
  ├── models.py               - Database models (tables)
  ├── requirements.txt        - Python dependencies list
  ├── .env                    - Environment variables (create this)
  ├── README.md               - Markdown documentation
  ├── README.txt              - This file (Windows setup guide)
  ├── instance/               - Database storage folder
  │   └── workoutbuddy.db    - SQLite database file
  ├── static/                 - Static files (CSS, images, JS)
  │   └── css/
  │       └── style.css       - Custom styles
  └── templates/              - HTML templates
      ├── base.html           - Base template
      ├── index.html          - Home page
      ├── muscle.html         - Muscle group page
      ├── exercise.html       - Exercise detail page
      ├── search.html         - Search results page
      ├── register.html       - Registration form
      ├── login.html          - Login form
      ├── workouts.html       - Workouts list
      ├── create_workout.html - Create workout form
      ├── log_workout.html    - Log workout form
      ├── logs.html           - Workout history
      ├── admin_login.html    - Admin login
      └── admin_add.html      - Add exercise form


Demo User Credentials:
-----------------------
Username: demo
Password: demo123

Use these credentials to test user features without creating a new account.


Security Best Practices:
------------------------
1. Change the SECRET_KEY in .env to a random string
2. Use a strong ADMIN_PASSWORD
3. Never commit .env file to version control
4. Do not use debug=True in production
5. Use environment variables for sensitive data


Development Tips:
-----------------
1. Keep virtual environment activated while working
2. Restart Flask server after code changes (unless using debug mode)
3. Check Command Prompt for error messages
4. Use browser Developer Tools (F12) for frontend debugging
5. Test on multiple browsers for compatibility


Database Management:
--------------------
To reset database:
  python app.py seed-db

To view database contents:
  - Install DB Browser for SQLite: https://sqlitebrowser.org/
  - Open: instance/workoutbuddy.db


Need Help?
----------
If you encounter issues not covered in this guide:
1. Check the error message in Command Prompt
2. Verify all installation steps were completed
3. Ensure all files are in correct locations
4. Check Python and package versions match requirements

================================================================================
                            END OF SETUP GUIDE
================================================================================

Version: 1.0
Last Updated: November 6, 2025
Compatible with: Windows 10, Windows 11
Python Version: 3.8+

Thank you for using Workout Buddy!
