# Python Keylogger

## Description
This Python script records keyboard input and sends the logged keys to an email address at regular intervals.  
The program runs for **3 days** and then automatically stops.

⚠️ IMPORTANT:  
This project is intended **only for educational purposes or testing on your own computer**.  
Using keyloggers on other people's devices without their consent may be illegal.

---

## Requirements

- Python 3.x
- Required Python package:

Install it with:

pip install pynput

---

## Configuration

Before running the script, open the file and set your email credentials:

GMAIL = "your_email@gmail.com"
PASSWORD = "your_app_password"

You may also change these settings:

DELAY = 10
Time in seconds between each email being sent.

STOP_AFTER = 3 * 24 * 60 * 60
How long the program runs before stopping (3 days).

---

## How It Works

1. The script starts a keyboard listener.
2. Every key pressed on the keyboard is saved to a list.
3. Every few seconds (defined by DELAY), the script sends the collected keys to the configured email.
4. After 3 days, the script automatically stops.

---

## Running the Script

Run the script using Python:

python keylogger.py

The program will then start logging keys in the background.

---

## Notes

- The script sends emails using Gmail's SMTP server.
- Modern Gmail accounts usually require an **App Password** instead of your normal password.
- The script logs keys globally, not just inside the terminal or editor.

---

## Educational Purpose

This project demonstrates:

- Keyboard input monitoring with pynput
- Sending emails using Python (smtplib)
- Basic timing and automation with Python
