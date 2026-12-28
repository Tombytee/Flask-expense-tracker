"""Expense Tracker - a beginner Flask project."""
import math
from datetime import date

from flask import Flask, abort, redirect, render_template, request, url_for

app = Flask(__name__)

CATEGORIES = ["Food", "Travel", "Study", "Shopping", "Bills", "Other"]

# Icon and colour used on the pages for each category.
STYLES = {
    "Food": ("🍔", "#f97316"), "Travel": ("🚌", "#0ea5e9"),
    "Study": ("📚", "#8b5cf6"), "Shopping": ("🛍️", "#ec4899"),
    "Bills": ("🧾", "#10b981"), "Other": ("✨", "#64748b"),
}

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


def category_rows():
    """Total and percentage share of each category, biggest first."""
    total = total_spent()
    rows = []
    for category in CATEGORIES:
        amount = sum(e["amount"] for e in expenses if e["category"] == category)
        if amount > 0:
            rows.append({"category": category, "amount": amount,
                         "percent": amount / total * 100})
    rows.sort(key=lambda row: row["amount"], reverse=True)
    return rows


def style_for(category):
    return STYLES.get(category, ("💠", "#6366f1"))


@app.context_processor
def template_helpers():
    """Makes style_for() usable inside every template."""
    return {"style_for": style_for}


@app.route("/")
def index():
    """GET: show all expenses and the total."""
    total = total_spent()
    rows = category_rows()
    return render_template(
        "index.html",
        expenses=list(reversed(expenses)),  # newest first
        total=total,
        average=total / len(expenses) if expenses else 0,
        top=rows[0]["category"] if rows else None,
    )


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
    rows = category_rows()
    # Build the colour slices of the donut chart.
    slices, start = [], 0
    for row in rows:
        end = start + row["percent"]
        colour = style_for(row["category"])[1]
        slices.append(f"{colour} {start:.2f}% {end:.2f}%")
        start = end
    return render_template("summary.html", rows=rows, total=total_spent(),
                           chart=", ".join(slices))


@app.route("/about")
def about():
    return render_template("about.html")


@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run()
