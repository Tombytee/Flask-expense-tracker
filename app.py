"""Expense Tracker - a beginner Flask project."""
import math
from datetime import date

from flask import Flask, abort, redirect, render_template, request, url_for

app = Flask(__name__)

CATEGORIES = ["Food", "Travel", "Study", "Shopping", "Bills", "Other"]

# Expenses are kept in a list (no database), so they reset when the app restarts.
expenses = []


def check_input(title, amount_text, category):
    """Return (amount, error). error is None when the input is valid."""
    if not title:
        return None, "Please enter what you spent the money on."
    if len(title) > 50:
        return None, "Keep the description within 50 characters."
    if not amount_text:
        return None, "Please enter an amount."
    try:
        amount = float(amount_text)
    except ValueError:
        return None, "Amount must be a number, for example 120 or 49.50."
    # float() also accepts "nan" and "inf", so reject those too.
    if not math.isfinite(amount):
        return None, "Amount must be a normal number."
    amount = round(amount, 2)
    if amount <= 0:
        return None, "Amount must be greater than zero."
    if amount > 1000000:
        return None, "Amount cannot be more than 10,00,000."
    if category not in CATEGORIES:
        return None, "Please choose a category from the list."
    return amount, None


def total_spent():
    return sum(item["amount"] for item in expenses)


@app.route("/")
def index():
    """GET: show all expenses and the total."""
    return render_template("index.html", expenses=expenses, total=total_spent())


@app.route("/add", methods=["GET", "POST"])
def add():
    """GET shows the form. POST checks the input and saves the expense."""
    error = None
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        amount_text = request.form.get("amount", "").strip()
        category = request.form.get("category", "")
        amount, error = check_input(title, amount_text, category)
        if error is None:
            expenses.append({
                "title": title,
                "amount": amount,
                "category": category,
                "date": date.today().strftime("%d %b %Y"),
            })
            # Redirect so that refreshing the page does not add it twice.
            return redirect(url_for("result", number=len(expenses)))
    return render_template("add.html", categories=CATEGORIES, error=error,
                           form=request.form)


@app.route("/result/<int:number>")
def result(number):
    """GET: confirm the expense that was just saved."""
    if number < 1 or number > len(expenses):
        abort(404)
    item = expenses[number - 1]
    category_total = sum(e["amount"] for e in expenses
                         if e["category"] == item["category"])
    return render_template("result.html", item=item, total=total_spent(),
                           category_total=category_total)


@app.route("/summary")
def summary():
    """GET: show how much was spent in each category."""
    total = total_spent()
    rows = []
    for category in CATEGORIES:
        amount = sum(e["amount"] for e in expenses if e["category"] == category)
        if amount > 0:
            rows.append({"category": category, "amount": amount,
                         "percent": amount / total * 100})
    rows.sort(key=lambda row: row["amount"], reverse=True)
    return render_template("summary.html", rows=rows, total=total)


@app.route("/about")
def about():
    return render_template("about.html")


@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run()
