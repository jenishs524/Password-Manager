# Password Manager

A simple and secure local password manager built in Python. This project allows users to store, retrieve, list, and delete passwords safely using encryption. It uses a master password, a derived encryption key, and a local SQLite database to keep passwords protected.

## Project Overview

This project is a command-line password manager that helps users manage their credentials securely from the terminal. It is designed for personal use and demonstrates how to combine:

- Password-based encryption
- Secure key derivation
- Local database storage
- Password generation
- Basic CRUD operations for stored credentials

## Features

- Create a master password during first-time setup
- Encrypt stored passwords before saving them
- Decrypt passwords when retrieving them
- Store service name, username, password, and optional notes
- List all saved services
- Generate strong random passwords
- Delete stored entries securely
- Use a local SQLite database for persistence

## Technologies Used

- Python 3
- SQLite
- cryptography library
- PBKDF2HMAC for key derivation
- Fernet symmetric encryption

## Project Files

- [password_manager.py](password_manager.py) - Main application logic
- [master.salt](master.salt) - Salt used to derive the encryption key
- [master.key](master.key) - Derived encryption key
- [vault.db](vault.db) - SQLite database storing password entries

## How It Works

1. The program creates a master password during first-time setup.
2. A salt and a derived encryption key are generated from the master password.
3. Passwords are encrypted using Fernet before being stored in the database.
4. The user can later unlock the vault by entering the master password.
5. Stored passwords can be retrieved, displayed, listed, or deleted.

## Installation

Make sure Python 3 is installed on your system.

Install the required dependency:

```bash
pip install cryptography
```

## Usage

Run the program with:

```bash
python password_manager.py
```

### Menu Options

1. Add password
2. Get password
3. List services
4. Generate password
5. Delete password
6. Exit

## Example Workflow

- First run: create a master password
- Add a password for a website or service
- Retrieve it later using the service name
- Generate a random strong password if needed

## Security Notes

This application is intended for personal/local use. Although passwords are encrypted before storage, the secrets are stored locally on the machine and should be protected like any other sensitive data.

Recommended precautions:

- Keep the master password strong and private
- Do not share the generated key or database files
- Back up your vault carefully
- Use this project only as a learning or personal password management tool

## License

This project is open-source and can be used for educational and personal purposes.
