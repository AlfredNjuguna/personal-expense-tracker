# Personal Expense Tracker

A web-based expense tracking application built with Python and Django. It allows users to record, manage and keep track of their expenses through a simple, user-friendly interface.

## Features

- Add new expenses.
- View recorded expenses.
- Edit existing expense records.
- Delete expenses.
- Calculate total expenses using Django database aggregation.
- Responsive interface styled with Bootstrap.

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- Bootstrap
- SQLite

## Screenshots

### Expense Tracker Dashboard

![Dashboard](screenshots/dashboard.png)

### Add Expense

![Add Expense](screenshots/add-expense.png)

### Edit Expense

![Edit Expense](screenshots/edit-expense.png)

## Getting Started

### 1. Clone the repository

bash
git clone https://github.com/AlfredNjuguna/personal-expense-tracker.git


### 2. Navigate into the project directory

bash
cd personal-expense-tracker

### 3. Create and activate a virtual environment
bash
python -m venv et_env

On Windows PowerShell:

powershell
.\et_env\Scripts\Activate.ps1

### 4. Install Django
bash
pip install django

### 5. Apply database migrations
bash
python manage.py migrate

### 6. Start the development server

bash
python manage.py runserver


Open your browser and visit:

`http://127.0.0.1:8000/`

## Project Structure

text
expense_tracker/
│
├── config/
├── expenses/
│   ├── migrations/
│   ├── templates/
│   │   └── expenses/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── .gitignore
├── manage.py
└── README.md

## Author

**Alfred Njuguna**

GitHub: https://github.com/AlfredNjuguna

## Screenshots

### Expense Tracker Dashboard
![Dashboard](screenshots/dashboard.png)

### Add Expense
![Add Expense](screenshots/add-expense.png)

### Edit Expense
![Edit Expense](screenshots/edit-expense.png)
