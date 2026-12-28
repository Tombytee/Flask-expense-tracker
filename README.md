# 💸 Expense Tracker

A simple web app to record daily spending and see where the money goes, built with **Python Flask**.

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.x-000000?logo=flask&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-templates-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-styling-1572B6)

![Home page](screenshots/1_home.png)

## ✨ Features

- ➕ Add an expense with a description, amount and category
- 📋 See all expenses with the total amount spent
- 📊 Category-wise summary with a donut chart and progress bars
- 🎨 Colourful, mobile-friendly design
- ✅ Input validation with friendly error messages
- 🔁 Refreshing after saving does not add the expense twice

## 🧭 Routes

| Route | Method | Purpose |
|---|---|---|
| `/` | GET | List all expenses and the total |
| `/add` | GET, POST | Show the form, check and save the input |
| `/result/<number>` | GET | Confirm the saved expense |
| `/summary` | GET | Category totals and percentage share |
| `/about` | GET | About the app |

## ☁️ Run in GitHub Codespaces

No installation is needed on your computer.

1. On this repository page, click the green **Code** button.
2. Open the **Codespaces** tab and click **Create codespace on main**.
3. Wait for the terminal to appear, then run:

```bash
pip install -r requirements.txt
python app.py
```

4. Click **Open in Browser** in the popup. No popup? Open the **Ports** tab and click the globe icon next to port **5000**.
5. To stop the app, press `Ctrl + C` in the terminal.

To run it again later, open https://github.com/codespaces, start your codespace and run:

```bash
git pull
pip install -r requirements.txt
python app.py
```

| Problem | Fix |
|---|---|
| `No module named 'flask'` | Run `pip install -r requirements.txt` |
| `Address already in use` | Run `pkill -f app.py`, then `python app.py` |
| Page shows error 502 | Check that `python app.py` is still running |
| `No such file or directory: app.py` | Run `cd /workspaces/Flask-expense-tracker` |

## 💻 Run on your computer

You need Python 3.9 or newer.

```bash
git clone https://github.com/Tombytee/Flask-expense-tracker.git
cd Flask-expense-tracker
```

Create and activate a virtual environment.

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Mac or Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install Flask and start the app:

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## 📁 Project structure

```
Flask-expense-tracker/
├── app.py              # Flask routes and input validation
├── requirements.txt
├── README.md
├── templates/          # HTML pages
├── static/
│   └── style.css
└── screenshots/
```

## 🖼️ Screenshots

| Add expense | Input validation |
|---|---|
| ![Add expense form](screenshots/2_form.png) | ![Validation error](screenshots/3_error.png) |

| Expense saved | Category summary |
|---|---|
| ![Saved expense](screenshots/4_result.png) | ![Category summary](screenshots/5_summary.png) |

## 🛡️ Input validation

The app shows an error message when:

- the description is blank or longer than 50 characters
- the amount is blank, not a number, zero or negative
- the amount is more than 10,00,000
- the category is not in the list

## 📝 Note

There is no database, so expenses are cleared when the app stops.

## 🔮 Future improvements

- Edit and delete expenses
- Save data in a database
- Monthly budget and reports

## 👤 Author

**Rudra Pratap Sahu**
