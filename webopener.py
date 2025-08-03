import requests # To send HTTP requests and check the website status
import time # To manage delays and timestamps
import webbrowser # To open the website in a browser automatically
import winsound # To play a beep sound on Windows when the site is online
from plyer import notification # To show desktop notifications

url = "https://preinscription.uiz.ac.ma/" #enter your link here !
interval = 5 # Time interval (in seconds) between each check
attempts = 0 # Counter for the number of attempts made
notified = False # Flag to ensure we notify only once when the site comes online

def beep():
    winsound.Beep(1000, 800)

def log_message(msg):
    timestamp = time.strftime("[%Y-%m-%d %H:%M:%S]")
    full_msg = f"{timestamp} {msg}"
    print(full_msg)
    with open("check_log.txt", "a", encoding="utf-8") as log:
        log.write(full_msg + "\n")

log_message(f"🔄 Starting to check {url} every {interval} seconds...")

while True:
    try:
        attempts += 1
        response = requests.get(url, timeout=10)
        status_code = response.status_code

        if status_code == 200 and not notified:
            log_message(f"✅ Website is back online! Attempt: {attempts}")

            webbrowser.open(url)

            notification.notify(
                title="🎉 Website Online!",
                message="You can now access preinscription.uiz.ac.ma",
                timeout=10
            )

            for _ in range(3):
                beep()
                time.sleep(1)

            break

        elif status_code == 403:
            log_message(f"⛔ Access denied (403) — IP might be blocked. Attempt: {attempts}")
        elif status_code == 429:
            log_message(f"⚠️ Too many requests (429) — Rate-limited. Attempt: {attempts}")
        else:
            log_message(f"❌ Still down (Status Code: {status_code}) — Attempt: {attempts}")

    except requests.exceptions.RequestException as e:
        log_message(f"❌ Network error or unreachable. Attempt: {attempts} | Error: {str(e)}")

    time.sleep(interval)
