class Blockchain:

    def __init__(self):
        self.chain = []
        self.transactions = []
        self.balance = {}

        self.chain.append({
            'index': 1,
            'transactions': [],
            'previous_hash': '0'
        })

    def add_transaction(self, sender, receiver, amount):
        amount = int(amount)

        if sender not in self.balance:
            self.balance[sender] = 100
        if receiver not in self.balance:
            self.balance[receiver] = 100

        if self.balance[sender] < amount:
            return False

        self.balance[sender] -= amount
        self.balance[receiver] += amount

        self.transactions.append({
            'sender': sender,
            'receiver': receiver,
            'amount': amount
        })

        return True

    def create_block(self):
        block = {
            'index': len(self.chain) + 1,
            'transactions': self.transactions,
            'previous_hash': 'hash'
        }
        self.transactions = []
        self.chain.append(block)