# Blockchain Wallet API (Hardhat + Python)

## Setup Instructions

### 1. Start Hardhat Node
npx hardhat node

### 2. Install Python Dependencies
pip install -r requirements.txt

### 3. Run Flask App
python app.py

## APIs

1. Create Wallet:
GET /create-wallet

2. Get Balance:
GET /balance/<address>

3. Send Transaction:
POST /send
