# Job Application Tracker

## Description
Job Application Tracker is a Python-based command-line application designed to help users manage and track their job applications efficiently. The application allows users to store job application details in a persistent SQLite database and perform full CRUD (Create, Read, Update, Delete) operations through a menu-driven interface.

## Features
- Add new job applications with company name, job role, application date, status, and notes  
- View all stored job applications in a clear, readable format  
- Update the status of an existing job application using a unique application ID  
- Delete job applications by ID  
- Menu-driven command-line interface  
- Persistent data storage using SQLite  

## Tech Stack
- Python  
- SQLite  
- VS Code  

## Project Structure
job_application_tracker/
│
├── main.py # Application logic and menu handling
├── database.py # Database connection and SQL operations
├── applications.db
└── README.md


## How to Run
1. Ensure Python is installed on your system  
2. Open the project folder in a terminal or VS Code  
3. Run the application using the command:
4. Follow the on-screen menu to manage job applications  

## Learning Outcomes
- Implemented full CRUD functionality using SQLite and Python  
- Practiced modular programming by separating database and application logic  
- Gained hands-on experience with SQL queries such as INSERT, SELECT, UPDATE, and DELETE  
- Improved understanding of Python functions, loops, and conditional logic  

## Future Improvements
- Add input validation for date and status fields  
- Implement search and filter functionality  
- Build a GUI or web-based version using Flask  


