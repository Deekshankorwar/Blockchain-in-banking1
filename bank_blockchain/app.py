from flask import Flask, render_template, request, redirect, url_for
from blockchain import Blockchain

app = Flask(__name__)
bank = Blockchain()

@app.route("/")
def home():
    return render_template("dashboard.html", accounts=bank.accounts, chain=bank.chain)

@app.route("/create_account", methods=["GET"])
def create_account():
    acc_no = request.args.get("account")
    balance = request.args.get("balance", 0)
    try:
        balance = int(balance)
    except:
        balance = 0
    bank.create_account(acc_no, balance)
    return redirect(url_for("home"))

@app.route("/transfer", methods=["GET"])
def transfer():
    sender = request.args.get("from")
    receiver = request.args.get("to")
    amount = request.args.get("amount")
    try:
        amount = int(amount)
    except:
        amount = 0
    bank.transfer(sender, receiver, amount)
    return redirect(url_for("home"))

@app.route("/verify")
def verify():
    valid = bank.is_chain_valid()
    return render_template("dashboard.html", accounts=bank.accounts, chain=bank.chain, valid=valid)

if __name__ == "__main__":
    app.run(debug=True)
