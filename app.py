from flask import Flask, render_template, request, redirect
from database.database import create_tables
from models.accounts import Account
from models.category import Category
from models.transactions import Transaction
from models.budget import Budget
from datetime import datetime
import re

app = Flask(__name__)


def resolve_month(month_str=None):
    if month_str and re.match(r"^\d{4}-(0[1-9]|1[0-2])$", month_str):
        return month_str
    return datetime.now().strftime("%Y-%m")


@app.template_filter("abs_money")
def abs_money_filter(value):
    try:
        return f"{abs(float(value or 0)):,.2f}"
    except (TypeError, ValueError):
        return "0.00"


@app.template_filter("short_date")
def short_date_filter(value):
    try:
        return datetime.strptime(str(value), "%Y-%m-%d").strftime("%b %d, %Y")
    except (TypeError, ValueError):
        return value


@app.template_filter("short_month")
def short_month_filter(value):
    try:
        return datetime.strptime(str(value), "%Y-%m").strftime("%b %Y")
    except (TypeError, ValueError):
        return value


@app.template_filter("long_month")
def long_month_filter(value):
    try:
        return datetime.strptime(str(value), "%Y-%m").strftime("%B %Y")
    except (TypeError, ValueError):
        return value


@app.context_processor
def inject_default_month():
    return {"current_month": datetime.now().strftime("%Y-%m")}


@app.route('/')
def home():
    current_month = resolve_month(request.args.get("month"))
    total_balance = Account.get_total_balance()
    monthly_income = Transaction.get_monthly_income(current_month)
    monthly_expenses = Transaction.get_monthly_expenses(current_month)
    net_cash_flow = monthly_income - monthly_expenses
    recent_transactions = Transaction.get_recent_transactions()
    category_expenses = Transaction.get_expenses_by_category(current_month)
    income_expense = Transaction.get_monthly_income_expense(current_month)
    budget_vs_actual = Budget.get_budget_vs_actual(current_month)
    return render_template(
        'index.html',
        current_month=current_month,
        total_balance=total_balance,
        monthly_income=monthly_income,
        monthly_expenses=monthly_expenses,
        net_cash_flow=net_cash_flow,
        recent_transactions=recent_transactions,
        category_expenses=category_expenses,
        income_expense=income_expense,
        budget_vs_actual=budget_vs_actual
    )

@app.route("/accounts", methods=["GET", "POST"])
def accounts():
    if request.method == "POST":
        name = request.form["name"]
        account_type = request.form["type"]
        opening_balance = request.form["opening_balance"]

        Account.create_account(name, account_type, opening_balance)

    accounts = Account.get_all_accounts()

    account_balances = {}

    for account in accounts:
        account_balances[account["id"]] = Account.get_current_balance(account["id"])

    return render_template(
        "accounts.html",
        accounts=accounts,
        account_balances=account_balances
    )

@app.route("/accounts/delete/<int:account_id>", methods=["POST"])
def delete_account(account_id):
    deleted = Account.delete_account(account_id)
    if not deleted:
        return "Cannot delete account because it has transactions.", 400


    return redirect("/accounts")
@app.route("/accounts/edit/<int:account_id>", methods=["GET", "POST"])
def edit_account(account_id):

    if request.method == "POST":
        name = request.form["name"]
        account_type = request.form["type"]
        opening_balance = request.form["opening_balance"]

        Account.update_account(
            account_id,
            name,
            account_type,
            opening_balance
        )

        return redirect("/accounts")

    accounts = Account.get_all_accounts()

    for account in accounts:
        if account["id"] == account_id:
            return render_template("edit_account.html", account=account)

    return "Account not found", 404
@app.route("/categories", methods=["GET", "POST"])
def categories():

    if request.method == "POST":
        name = request.form["name"]
        category_type = request.form["type"]

        Category.create_category(name, category_type)

    categories = Category.get_all_categories()

    return render_template(
        "categories.html",
        categories=categories
    )

@app.route("/categories/delete/<int:category_id>", methods=["POST"])
def delete_category(category_id):
    deleted = Category.delete_category(category_id)
    if not deleted:
        return "Cannot delete category because it is used by transactions.", 400


    return redirect("/categories")

@app.route("/categories/edit/<int:category_id>", methods=["GET", "POST"])
def edit_category(category_id):

    if request.method == "POST":
        name = request.form["name"]
        category_type = request.form["type"]

        Category.update_category(
            category_id,
            name,
            category_type
        )

        return redirect("/categories")

    categories = Category.get_all_categories()

    for category in categories:
        if category["id"] == category_id:
            return render_template(
                "edit_category.html",
                category=category
            )

    return "Category not found", 404
@app.route("/transactions", methods=["GET", "POST"])
def transactions():

    if request.method == "POST":

        transaction_type = request.form["type"]
        amount = request.form["amount"]
        date = request.form["date"]
        description = request.form["description"]

        if transaction_type == "Income":
            account_id = request.form["account_id"]
            category_id = request.form["category_id"]

            Transaction.create_income(
                amount,
                date,
                description,
                account_id,
                category_id
            )

        elif transaction_type == "Expense":
            account_id = request.form["account_id"]
            category_id = request.form["category_id"]

            Transaction.create_expense(
                amount,
                date,
                description,
                account_id,
                category_id
            )

        elif transaction_type == "Transfer":
            from_account_id = request.form["from_account_id"]
            to_account_id = request.form["to_account_id"]

            Transaction.create_transfer(
                amount,
                date,
                description,
                from_account_id,
                to_account_id
            )

        return redirect("/transactions")

    accounts = Account.get_all_accounts()
    categories = Category.get_all_categories()
    transactions = Transaction.get_all_transactions()

    return render_template(
        "transactions.html",
        accounts=accounts,
        categories=categories,
        transactions=transactions
    )
@app.route("/transactions/delete/<int:transaction_id>", methods=["POST"])
def delete_transaction(transaction_id):
    Transaction.delete_transaction(transaction_id)
    return redirect("/transactions")

@app.route("/transactions/edit/<int:transaction_id>", methods=["GET", "POST"])
def edit_transaction(transaction_id):

    if request.method == "POST":

        transaction_type = request.form["type"]
        amount = request.form["amount"]
        date = request.form["date"]
        description = request.form["description"]

        if transaction_type == "Income":

            account_id = request.form["account_id"]
            category_id = request.form["category_id"]

            Transaction.update_income(
                transaction_id,
                amount,
                date,
                description,
                account_id,
                category_id
            )

        elif transaction_type == "Expense":

            account_id = request.form["account_id"]
            category_id = request.form["category_id"]

            Transaction.update_expense(
                transaction_id,
                amount,
                date,
                description,
                account_id,
                category_id
            )

        elif transaction_type == "Transfer":

            from_account_id = request.form["from_account_id"]
            to_account_id = request.form["to_account_id"]

            Transaction.update_transfer(
                transaction_id,
                amount,
                date,
                description,
                from_account_id,
                to_account_id
            )

        return redirect("/transactions")

    transactions = Transaction.get_all_transactions()

    for transaction in transactions:
        if transaction["id"] == transaction_id:

            accounts = Account.get_all_accounts()
            categories = Category.get_all_categories()

            return render_template(
                "edit_transaction.html",
                transaction=transaction,
                accounts=accounts,
                categories=categories
            )

    return "Transaction not found", 404


def _budget_status(pct):
    if pct > 100:
        return "Over Budget"
    if pct >= 80:
        return "Near Limit"
    return "Within Budget"


@app.route("/budgets", methods=["GET", "POST"])
def budgets():
    if request.method == "POST":
        category_id = request.form["category_id"]
        month = request.form["month"]
        limit_amount = request.form["limit_amount"]
        Budget.create_budget(category_id, month, limit_amount)
        return redirect(f"/budgets?month={month}")

    selected_month = resolve_month(request.args.get("month"))
    raw_budgets = Budget.get_all_budgets()
    categories = Category.get_all_categories()
    expense_categories = [c for c in categories if c["type"] == "Expense"]

    budget_items = []
    for b in raw_budgets:
        limit_amt = float(b["limit_amount"])
        actual_amt = float(Budget.get_actual_spending(b["category_id"], b["month"]))
        remaining_amt = limit_amt - actual_amt
        pct = (actual_amt / limit_amt * 100) if limit_amt > 0 else 0.0
        budget_items.append({
            "id": b["id"],
            "category_id": b["category_id"],
            "category_name": b["category_name"],
            "month": b["month"],
            "limit_amount": limit_amt,
            "actual": actual_amt,
            "remaining": remaining_amt,
            "pct": pct,
            "bar_width": min(pct, 100.0),
            "status": _budget_status(pct),
        })

    month_items = [item for item in budget_items if item["month"] == selected_month]
    total_budget = sum(item["limit_amount"] for item in month_items)
    total_spent = sum(item["actual"] for item in month_items)
    total_remaining = total_budget - total_spent
    overall_pct = (total_spent / total_budget * 100) if total_budget > 0 else 0.0
    within_or_near_count = sum(1 for item in month_items if item["status"] != "Over Budget")
    over_budget_items = [item for item in month_items if item["status"] == "Over Budget"]

    return render_template(
        "budgets.html",
        current_month=selected_month,
        budgets=budget_items,
        categories=categories,
        expense_categories=expense_categories,
        total_budget=total_budget,
        total_spent=total_spent,
        total_remaining=total_remaining,
        overall_pct=overall_pct,
        overall_bar_width=min(overall_pct, 100.0),
        month_budget_count=len(month_items),
        within_or_near_count=within_or_near_count,
        over_budget_items=over_budget_items,
    )


@app.route("/budgets/edit/<int:budget_id>", methods=["GET", "POST"])
def edit_budget(budget_id):
    if request.method == "POST":
        category_id = request.form["category_id"]
        month = request.form["month"]
        limit_amount = request.form["limit_amount"]
        Budget.update_budget(budget_id, category_id, month, limit_amount)
        return redirect(f"/budgets?month={month}")

    all_budgets = Budget.get_all_budgets()
    for budget in all_budgets:
        if budget["id"] == budget_id:
            categories = Category.get_all_categories()
            expense_categories = [c for c in categories if c["type"] == "Expense"]
            return render_template(
                "edit_budget.html",
                budget=budget,
                categories=categories,
                expense_categories=expense_categories,
            )

    return "Budget not found", 404


@app.route("/budgets/delete/<int:budget_id>", methods=["POST"])
def delete_budget(budget_id):
    Budget.delete_budget(budget_id)
    return redirect("/budgets")


if __name__ == "__main__":
    create_tables()
    app.run(debug=True)