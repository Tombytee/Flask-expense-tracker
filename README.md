# Flask Expense Tracker

A beginner Flask web app to record daily expenses and see spending by category.

## Features
- Add an expense (description, amount, category)
- View all expenses with the total
- Category-wise summary with percentage share
- Input validation with friendly error messages

## Routes
| Route | Method | Purpose |
|---|---|---|
| `/` | GET | List expenses and total |
| `/add` | GET, POST | Show the form and save an expense |
| `/result/<number>` | GET | Confirm the saved expense |
| `/summary` | GET | Category-wise totals |
| `/about` | GET | About the app |

## How to run
1. Install Python 3.9 or newer.
2. Open a terminal in the project folder.
3. Create and activate a virtual environment:
   - Windows: `python -m venv venv` then `venv\Scripts\activate`
   - Mac/Linux: `python3 -m venv venv` then `source venv/bin/activate`
4. Install Flask: `pip install -r requirements.txt`
5. Start the app: `python app.py`
6. Open http://127.0.0.1:5000 in your browser.

Data is stored in memory, so it is cleared when the app stops.

## Screenshots
![Home](screenshots/1_home.png)
![Add expense](screenshots/2_form.png)
![Validation error](screenshots/3_error.png)
![Saved](screenshots/4_result.png)
![Summary](screenshots/5_summary.png)
![About](screenshots/6_about.png)
