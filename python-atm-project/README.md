# Python ATM Simulation

A simple ATM / bank simulation written in Python. It has a console version and a window (GUI) version.

## Features
- Login with account number and PIN (PIN is hidden while typing)
- Check balance, deposit and withdraw cash
- Transfer money to another account
- Mini statement (last 5 transactions)
- Change PIN
- Account locks after 3 wrong PIN attempts
- Data is saved in a JSON file, so balances stay after closing the program

## Technologies Used
- Python 3
- Tkinter (for the GUI version)
- JSON (file handling)
- Git and GitHub

## Project Files
- atm.py: console version
- atm_gui.py: window version (Tkinter)
- accounts.json: created automatically on first run

## How to Run
1. Install Python 3 from python.org.
2. Download or clone this repository.
3. Open the folder in VS Code or a terminal.
4. Run one of these commands:

```bash
python atm.py        # console version
python atm_gui.py    # window version
```

## Demo Login
| Account | PIN |
|---|---|
| 1001 | 1111 |
| 1002 | 2222 |
| 1003 | 3333 |

## Security Notes
- PINs are stored as salted hashes (PBKDF2), not as plain text.
- This is a learning project and not a real banking system.

## Author
Maryam Nadeem
