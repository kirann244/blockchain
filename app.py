from flask import Flask, jsonify, request
from web3 import Web3


app = Flask(__name__)

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

@app.route("/")
def home():
    return "Blockchain Wallet API Running"

@app.route("/create-wallet", methods=["GET"])
def create_wallet():
    account = w3.eth.account.create()
    return jsonify({
        "address": account.address,
        "private_key": account.key.hex()
    })

@app.route("/balance/<address>", methods=["GET"])
def get_balance(address):
    balance = w3.eth.get_balance(address)
    ether = w3.from_wei(balance, 'ether')
    return jsonify({
        "address": address,
        "balance": str(ether)
    })

@app.route("/send", methods=["POST"])
def send_transaction():
    data = request.json
    sender = data["from"]
    private_key = data["private_key"]
    receiver = data["to"]
    amount = data["amount"]

    nonce = w3.eth.get_transaction_count(sender)

    tx = {
        'nonce': nonce,
        'to': receiver,
        'value': w3.to_wei(amount, 'ether'),
        'gas': 21000,
        'gasPrice': w3.to_wei('50', 'gwei')
    }

    signed_tx = w3.eth.account.sign_transaction(tx, private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)

    return jsonify({
        "tx_hash": tx_hash.hex()
    })

if __name__ == "__main__":
    app.run(debug=True)
