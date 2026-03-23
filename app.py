from flask import Flask, render_template, request, redirect, session
from blockchain import Blockchain
from users import users
import qrcode
import os

app = Flask(__name__)
app.secret_key = "secret123"
blockchain = Blockchain()

# QR folder
if not os.path.exists("static"):
    os.makedirs("static")

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login_post():
    username = request.form['username']
    password = request.form['password']

    if username in users and users[username] == password:
        session['user'] = username
        return redirect('/')
    else:
        return "❌ Invalid login"

@app.route('/register', methods=['POST'])
def register():
    users[request.form['username']] = request.form['password']
    return redirect('/login')

@app.route('/')
def index():
    if 'user' not in session:
        return redirect('/login')

    return render_template(
        'index.html',
        chain=blockchain.chain,
        balance=blockchain.balance,
        user=session['user']
    )

@app.route('/transaction', methods=['POST'])
def transaction():
    sender = session['user']
    receiver = request.form['receiver']
    amount = request.form['amount']

    success = blockchain.add_transaction(sender, receiver, amount)

    if success:
        blockchain.create_block()
    else:
        return "❌ Insufficient Balance"

    return redirect('/')

# 🔥 QR GENERATION
@app.route('/generate_qr')
def generate_qr():
    user = session['user']
    data = f"Pay to {user}"

    img = qrcode.make(data)
    path = f"static/{user}_qr.png"
    img.save(path)

    return render_template(
    'index.html',
    chain=blockchain.chain,
    balance=blockchain.balance,
    user=session['user']
)

if __name__ == '__main__':
    app.run(debug=True)