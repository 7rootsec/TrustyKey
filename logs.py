from datetime import datetime
import requests

LOG_FILE = "logs/logs.txt"

def txt_failed_logs(otp):
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ip = requests.get("https://api.ipify.org/").text

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{current_time} | FAILED OTP | IP: {ip} | OTP: {otp}\n")

def txt_success_logs(otp):
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ip = requests.get("https://api.ipify.org/").text

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{current_time} | SUCCESS OTP | IP: {ip} | OTP: {otp}\n")