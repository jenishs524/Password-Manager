Password Manager
A simple and secure local password manager built in Python. This project allows users to store, retrieve, list, and delete passwords safely using encryption. It uses a master password, a derived encryption key, and a local SQLite database to keep passwords protected.

Project Overview
This project is a command-line password manager that helps users manage their credentials securely from the terminal. It is designed for personal use and demonstrates how to combine:

Password-based encryption
Secure key derivation
Local database storage
Password generation
Basic CRUD operations for stored credentials
Features
Create a master password during first-time setup
Encrypt stored passwords before saving them
Decrypt passwords when retrieving them
Store service name, username, password, and optional notes
List all saved services
Generate strong random passwords
Delete stored entries securely
Use a local SQLite database for persistence
Technologies Used
Python 3
SQLite
cryptography library
PBKDF2HMAC for key derivation
Fernet symmetric encryption

Project Files
password_manager.py - Main application logic
master.salt - Salt used to derive the encryption key
master.key - Derived encryption key
vault.db - SQLite database storing password entries

How It Works
The program creates a master password during first-time setup.
A salt and a derived encryption key are generated from the master password.
Passwords are encrypted using Fernet before being stored in the database.
The user can later unlock the vault by entering the master password.
Stored passwords can be retrieved, displayed, listed, or deleted.
Installation
Make sure Python 3 is installed on your system.

Install the required dependency:
pip install cryptography

Usage
Run the program with:
python password_manager.py

Menu Options
Add password
Get password
List services
Generate password
Delete password
Exit
Security Notes
This application is intended for personal/local use. Although passwords are encrypted before storage, the secrets are stored locally on the machine and should be protected like any other sensitive data.

