# Simple Python 2FA

A lightweight script to generate TOTP (Time-based One-Time Password) codes directly in your terminal. It works exactly like Google Authenticator but runs on your computer.

## Use case
* You love the terminal!!
* You want it to work across devices (just copy the file to all devices)
* You have a phond without Google services and therefore can't install a typicall app for it.

## Setup
1. Open `2fa.py` in any text editor.
2. Locate the `codes` dictionary at the top of the file.
3. Add your accounts and secret keys (the code provided by the website when you enable 2FA).

```python
codes = {
    "github": "YOUR_SECRET_KEY_HERE",
    "oracle": "ANOTHER_SECRET_KEY",
}
```

## Usage
Run the script using Python 3. No external libraries are needed.

**Default (Github):**
```bash
python3 2fa.py
```

**Specific Account:**
```bash
python3 2fa.py oracle
```

The script will display the current 6-digit code and a live countdown timer until it expires. Press `Ctrl+C` to exit.

## How it works
This script implements the standard **TOTP algorithm (RFC 6238)** used by most 2FA apps:
1.  **Time Sync:** It takes the current Unix time and divides it into 30-second windows.
2.  **Decoding:** It cleans and decodes your Base32 secret key.
3.  **Hashing:** It combines the time window and your key using **HMAC-SHA1** encryption.
4.  **Truncation:** It grabs specific bits from the hash to generate the final 6-digit code.
