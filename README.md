Python Login System
A simple command-line authentication system written in Python.
This project was created to practice Python programming, password security and data storage.
Features:
User registration and login.
Password hashing using hashlib.scrypt.
Unique salt for every user.
Change password.
Delete account.
Save and load user data using JSON.
Technologies:
Python 3
hashlib
secrets
json
time
Installation:
Clone the repository:
git clone https://github.com/neo123-star/Python-Login-System.git
Run the program:
python "Login System.py"
Security:
Passwords are hashed using scrypt with individual salts. Password hashes are compared using secrets.compare_digest().
This is an educational project and is not intended for production use.
Author: neo123-star
Status: In development.

