# Simple Bank Account Simulator

A training banking app (no real money) made with Python 3 and Tkinter. Level: Beginner.

## Features
Create account, sign in, deposit, withdraw, transfer, history, change PIN, delete account.
Data is saved in `bank_data.json`.

## How to run
`python app.py`


## Manual test cases
| # | Input | Expected output | Actual output |
|---|-------|-----------------|---------------|
| 1 | New login `alice`, PIN `1111` | Account created, balance 0 | "Account created.", balance 0 KZT |
| 2 | Deposit `500` | Balance 500 | "Deposit completed.", balance 500 KZT |
| 3 | Deposit `abc` | "Enter a whole positive number." | "Enter a whole positive number." |
| 4 | Withdraw `900` with balance 500 | "Not enough money." | "Not enough money." |
| 5 | Sign in with a wrong PIN | "Wrong login or PIN." | "Wrong login or PIN." |
| 6 | Transfer `100` to unknown login | "Receiver not found." | "Receiver not found." |
| 7 | Close the app, open it, sign in | Balance and history are still there | Balance 500 KZT, history shows "Deposit +500" |

## Screenshots
![Start page](screenshots/start.png)
![Menu](screenshots/menu.png)
![Error message](screenshots/error.png)
![History](screenshots/history.png)

## AI use
I described in my prompt how the code should be structured.
Claude (AI assistant) generated the first version of the code and this README
based on my requirements. It also generated automated tests, which I removed.
I checked the app with the manual test cases below.

## Problem
Beginners need a safe way to practise basic banking operations without real money. This app simulates them and saves the data between runs.
