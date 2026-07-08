#!/usr/bin/env python3
import os
import sqlite3
import secrets
import string
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64
import getpass

DB_FILE = "vault.db"
KEY_FILE = "master.key"
SALT_FILE = "master.salt"

def derive_key(master_password, salt):
    """Derive a Fernet key from master password and salt."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    key = base64.urlsafe_b64encode(kdf.derive(master_password.encode()))
    return key

def init_db():
    """Create the database and table if not exists."""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS passwords (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            service TEXT NOT NULL,
            username TEXT NOT NULL,
            encrypted_password TEXT NOT NULL,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def setup_master():
    """First-time setup: create master key and salt."""
    master_pw = getpass.getpass("Create a master password: ")
    confirm = getpass.getpass("Confirm master password: ")
    if master_pw != confirm:
        print("[!] Passwords do not match.")
        return False
    salt = os.urandom(16)
    key = derive_key(master_pw, salt)
    with open(KEY_FILE, 'wb') as f:
        f.write(key)
    with open(SALT_FILE, 'wb') as f:
        f.write(salt)
    print("[+] Master password set successfully.")
    return True

def unlock():
    """Unlock the vault: load key and salt, verify master password."""
    if not (os.path.exists(KEY_FILE) and os.path.exists(SALT_FILE)):
        print("[!] No master password set. Run setup first.")
        return None
    master_pw = getpass.getpass("Enter master password: ")
    with open(SALT_FILE, 'rb') as f:
        salt = f.read()
    key = derive_key(master_pw, salt)
    with open(KEY_FILE, 'rb') as f:
        stored_key = f.read()
    if key == stored_key:
        return Fernet(key)
    else:
        print("[!] Incorrect master password.")
        return None

def add_password(cipher):
    """Add a new password entry."""
    service = input("Service name: ")
    username = input("Username: ")
    password = input("Password (or 'g' to generate): ")
    if password.lower() == 'g':
        password = generate_password()
        print(f"Generated password: {password}")
    notes = input("Notes (optional): ")
    encrypted = cipher.encrypt(password.encode()).decode()
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT INTO passwords (service, username, encrypted_password, notes) VALUES (?,?,?,?)",
              (service, username, encrypted, notes))
    conn.commit()
    conn.close()
    print(f"[+] Password for {service} added.")

def get_password(cipher):
    """Retrieve and decrypt a password."""
    service = input("Service name: ")
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT username, encrypted_password, notes FROM passwords WHERE service=?", (service,))
    row = c.fetchone()
    conn.close()
    if row:
        username, encrypted, notes = row
        password = cipher.decrypt(encrypted.encode()).decode()
        print(f"\nService: {service}")
        print(f"Username: {username}")
        print(f"Password: {password}")
        if notes:
            print(f"Notes: {notes}")
    else:
        print("[!] No entry found for that service.")

def list_services():
    """List all stored services."""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT service, username, created_at FROM passwords ORDER BY service")
    rows = c.fetchall()
    conn.close()
    if not rows:
        print("[!] No passwords stored.")
        return
    print("\nStored services:")
    for service, username, created in rows:
        print(f"  {service} (username: {username}) - added: {created}")

def generate_password(length=16):
    """Generate a strong random password."""
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()"
    return ''.join(secrets.choice(alphabet) for _ in range(length))

def delete_password(cipher):
    """Delete a password entry."""
    service = input("Service name to delete: ")
    confirm = input(f"Are you sure you want to delete {service}? (y/n): ")
    if confirm.lower() != 'y':
        print("Canceled.")
        return
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("DELETE FROM passwords WHERE service=?", (service,))
    if c.rowcount > 0:
        conn.commit()
        print(f"[+] Deleted {service}.")
    else:
        print("[!] No entry found.")
    conn.close()

def main():
    init_db()

    # Check if master password is set
    if not (os.path.exists(KEY_FILE) and os.path.exists(SALT_FILE)):
        print("[*] First-time setup: create a master password.")
        if not setup_master():
            return

    cipher = unlock()
    if not cipher:
        return

    while True:
        print("\n" + "=" * 40)
        print("  PASSWORD MANAGER")
        print("=" * 40)
        print("1. Add password")
        print("2. Get password")
        print("3. List services")
        print("4. Generate password")
        print("5. Delete password")
        print("6. Exit")
        choice = input("\nChoose option: ")

        if choice == '1':
            add_password(cipher)
        elif choice == '2':
            get_password(cipher)
        elif choice == '3':
            list_services()
        elif choice == '4':
            length = int(input("Password length (default 16): ") or 16)
            print(f"Generated: {generate_password(length)}")
        elif choice == '5':
            delete_password(cipher)
        elif choice == '6':
            print("[*] Exiting.")
            break
        else:
            print("[!] Invalid choice.")

if __name__ == "__main__":
    main()
