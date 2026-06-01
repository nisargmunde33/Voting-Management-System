# Voting Management System using Blockchain

## Project Overview

This project implements a simple Blockchain-based Voting Management System using Python. The system allows an administrator to add candidates and voters, enables voters to cast votes securely, stores voting transactions in a blockchain, and validates the integrity of the blockchain.

## Features

* Add Candidate
* Add Voter
* Cast Vote
* Print Blockchain
* Validate Blockchain
* Prevent Duplicate Candidate IDs
* Prevent Duplicate Voter IDs
* Prevent Double Voting
* SHA-256 Hashing for Block Security

## Technologies Used

* Python 3
* Object-Oriented Programming (OOP)
* SHA-256 Hashing
* Blockchain Concepts

## System Entities

### Voter

* voter_id
* name
* has_voted

### Candidate

* candidate_id
* name

### Block

* Index
* Timestamp
* Vote Data
* Previous Hash
* Current Hash

## Menu Options

1. Add Candidate
2. Add Voter
3. Cast Vote
4. Print Blockchain
5. Validate Chain
6. Exit

## How to Run

1. Install Python 3 on your system.
2. Download or clone the repository.
3. Open a terminal in the project folder.
4. Run the following command:

python voting_blockchain.py

## Validation Rules

* Duplicate Candidate IDs are not allowed.
* Duplicate Voter IDs are not allowed.
* A voter can vote only once.
* Blockchain integrity is verified through hash validation.

## Sample Workflow

1. Add candidates.
2. Add voters.
3. Cast votes.
4. Print blockchain records.
5. Validate blockchain.
6. Exit the application.

## Learning Outcomes

This project demonstrates:

* Blockchain fundamentals
* Hash generation using SHA-256
* Data integrity verification
* Object-Oriented Programming in Python
* Menu-driven console application development

## Author

Submitted as part of the Blockchain Voting Management System Assignment.
