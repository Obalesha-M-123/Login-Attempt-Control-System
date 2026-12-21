# Login Attempt Control System

## Project Description
A Python-based secure login system that temporarily locks an account after repeated incorrect password attempts.

## Features
- Password hashing using PBKDF2-HMAC SHA-256.
- Random salt generation.
- Secure password comparison using hmac.compare_digest().
- Account lock after 3 incorrect attempts.
- 5-minute account lock duration.
- Remaining lock time display.
- Generic error message for unknown usernames and incorrect passwords.
- Login activity logging using Python logging.

## Security Rules
1. Passwords are never stored as plain text.
2. Each password uses a random 16-byte salt.
3. PBKDF2-HMAC uses SHA-256 with 600,000 iterations.
4. Three incorrect attempts trigger a 5-minute lock.
5. Successful login resets the failed attempt counter.
6. Login attempts are recorded in login.log.

## Technologies Used
- Python
- hashlib
- hmac
- os
- time
- logging
- getpass

## How to Run

No external libraries are required.

```bash
python login_system.py
```

## Test Cases

| Test | Expected Result |
|---|---|
| Register user | Registration successful |
| Correct password | Login successful |
| First wrong password | 2 attempts remaining |
| Second wrong password | 1 attempt remaining |
| Third wrong password | Account locked for 5 minutes |
| Correct password during lock | Login refused |
| Unknown username | Generic error message |
| Login activity | Recorded in login.log |

## Important Note
This is an educational prototype. User accounts and lock states are stored in memory and reset when the program exits. A persistent database is required for production use.

## Author
Login Attempt Control System Project