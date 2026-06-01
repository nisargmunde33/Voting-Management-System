import hashlib
import datetime

class Voter:
    def __init__(self, voter_id, name):
        self.voter_id = voter_id
        self.name = name
        self.has_voted = False

class Candidate:
    def __init__(self, candidate_id, name):
        self.candidate_id = candidate_id
        self.name = name

class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = str(self.index) + str(self.timestamp) + str(self.data) + str(self.previous_hash)
        return hashlib.sha256(block_string.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, datetime.datetime.now(), "Genesis Block", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, data):
        previous_block = self.get_latest_block()
        new_block = Block(
            len(self.chain),
            datetime.datetime.now(),
            data,
            previous_block.hash
        )
        self.chain.append(new_block)

    def validate_chain(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.calculate_hash():
                return False

            if current.previous_hash != previous.hash:
                return False

        return True

    def print_chain(self):
        for block in self.chain:
            print("\n---------------------")
            print("Index:", block.index)
            print("Timestamp:", block.timestamp)
            print("Data:", block.data)
            print("Previous Hash:", block.previous_hash)
            print("Hash:", block.hash)

blockchain = Blockchain()
voters = {}
candidates = {}

while True:
    print("\n===== Voting Blockchain System =====")
    print("1. Add Candidate")
    print("2. Add Voter")
    print("3. Cast Vote")
    print("4. Print Blockchain")
    print("5. Validate Chain")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        candidate_id = input("Candidate ID: ")

        if candidate_id in candidates:
            print("Candidate ID already exists.")
        else:
            name = input("Candidate Name: ")
            candidates[candidate_id] = Candidate(candidate_id, name)
            print("Candidate added successfully.")

    elif choice == "2":
        voter_id = input("Voter ID: ")

        if voter_id in voters:
            print("Voter ID already exists.")
        else:
            name = input("Voter Name: ")
            voters[voter_id] = Voter(voter_id, name)
            print("Voter added successfully.")

    elif choice == "3":
        voter_id = input("Enter Voter ID: ")

        if voter_id not in voters:
            print("Voter not found.")
            continue

        voter = voters[voter_id]

        if voter.has_voted:
            print("This voter has already voted.")
            continue

        candidate_id = input("Enter Candidate ID: ")

        if candidate_id not in candidates:
            print("Candidate not found.")
            continue

        vote_data = {
            "voter_id": voter_id,
            "candidate_id": candidate_id
        }

        blockchain.add_block(vote_data)
        voter.has_voted = True
        print("Vote cast successfully.")

    elif choice == "4":
        blockchain.print_chain()

    elif choice == "5":
        print("Blockchain is valid." if blockchain.validate_chain() else "Blockchain is invalid.")

    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("Invalid choice.")
