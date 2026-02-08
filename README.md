
# TrustyKey 🔐✨

[![Python](https://img.shields.io/badge/python-3.14-blue?logo=python\&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Build](https://img.shields.io/badge/build-passing-brightgreen)](#)

**TrustyKey** is a lightweight, Python-based **Two-Factor Authentication (2FA) & Multi-Factor Authentication (MFA) system**.
It’s perfect for students, developers, and cybersecurity enthusiasts to experiment with **OTP generation, QR code provisioning, and secure login flows** — in a simple, fun, and safe way.

---

## Features ✨

* 🔑 Generate **TOTP-based OTPs** for accounts
* 📱 Create **MFA/2FA QR codes** for easy setup in authenticator apps
* 📝 Supports **backup codes** for account recovery
* ⏱ Built-in **rate-limiting** to prevent OTP brute-force attacks
* 📜 Logs every OTP attempt — **success or failure** — with timestamps and IPs
* 🌐 Optional **Discord webhook logging** for real-time monitoring
* 💻 Fully **UTF-8 compatible**, supports Unicode symbols in logs and reports

---

## Installation 🛠

```bash
git clone https://github.com/7rootsec/TrustyKey.git
cd TrustyKey
pip install -r requirements.txt
```

**Requirements:**

* Python 3.10+
* `pyotp`
* `requests`


---

## Usage 🚀

### Generate and verify OTP

```python
from otp import generate_otp, verify_otp
from logs import txt_success_logs, txt_failed_logs

otp_code = generate_otp(user_id="user@example.com")
print("Your OTP is:", otp_code)

user_input = input("Enter your OTP: ")
if verify_otp(user_input, user_id="user@example.com"):
    print("✅ OTP Verified!")
    txt_success_logs(user_input)
else:
    print("❌ OTP Invalid!")
    txt_failed_logs(user_input)
```

---

### Generate QR code for MFA setup

```python
from otp import generate_qr

generate_qr(user_id="user@example.com", issuer="TrustyKey")
```

### 🌐 Generated HTML Report

<img width="1311" height="807" alt="image" src="https://github.com/user-attachments/assets/de0dfaa6-707e-4fd4-871d-8cf5b91b7099" />


### Logs 📜

All OTP attempts are saved in `logs/logs.txt`:

```
Timestamp | Status | IP | OTP
```

**Example log:**

<img width="568" height="128" alt="image" src="https://github.com/user-attachments/assets/07ed7e86-0f2e-43d8-b1b5-9f4efe18be86" />


---

## Security Notes 🔐

* **Do not store secrets in plaintext** — this is for testing/educational purposes.
* OTPs are **time-based** and expire quickly.
* For production use, combine with **secure databases and HTTPS endpoints**.

---

## Contributing 🤝

We welcome contributions! You can:

* Add new OTP algorithms (HOTP, Push OTP, etc.)
* Improve logging or add analytics
* Create GUI interfaces or web dashboards

---

## License 📄

MIT License — free to use, modify, and share.
---

### Why TrustyKey? 💡

TrustyKey is a **friendly Python playground for learning MFA & OTP systems**.
It’s simple enough for beginners to explore but robust enough to simulate **real-world security flows**.
Whether you’re logging attempts, generating QR codes, or experimenting with 2FA, TrustyKey makes it **safe, fun, and educational**.

