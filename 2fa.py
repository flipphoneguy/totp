#!/usr/bin/env python3

"""
PUT ALL YOUR SECRET CODES HERE.
replace the placeholders with the code.
you can add more accounts as needed just keep the same syntax.
"""
codes = {
    "github": "ENTER_CODE_HERE",
    "oracle": "ENTER_CODE_HERE",
}

import hmac, base64, struct, hashlib, time, sys, os

def generate_totp(secret):
    try:
        # Remove spaces
        clean_secret = secret.replace(' ', '').upper()
        # Add padding if missing
        padding = '=' * (-len(clean_secret) % 8)
        key = base64.b32decode(clean_secret + padding)
        # Calculate standard TOTP
        counter = struct.pack(">Q", int(time.time() / 30))
        mac = hmac.new(key, counter, hashlib.sha1).digest()
        offset = mac[-1] & 0x0F
        binary = struct.unpack(">L", mac[offset:offset+4])[0] & 0x7FFFFFFF
        code = str(binary % 1000000).zfill(6)

        remaining = 30 - (int(time.time()) % 30)
        return code, remaining
    except Exception as e:
        return None, f"Error: {e}"


if __name__ == "__main__":
    account = sys.argv[1].lower() if len(sys.argv) > 1 else "github"

    if account not in codes:
        print(f"{account} isn't a saved key.\nYour keys are {list(codes.keys())}.\nadd more by editting this script.")
        sys.exit(1)

    secret = codes[account]
    print(f"Generating TOTP for: {account}")

    iterations = 0
    try:
        while True:
            if iterations > 120: print(); break
            otp, remaining = generate_totp(secret)
            if not otp:
                print(remaining) # Print error
                break

            sys.stdout.write(f"\rCode: \033[1;32m{otp}\033[0m | Expires in: {remaining:02d}s  ")
            sys.stdout.flush()
            iterations += 1
            time.sleep(0.5)

    except KeyboardInterrupt:
        print("\nExited.")
