# Script 21 – SSL Certificate Expiry Checker

# Real-world scenario: An SSL certificate is about to expire, potentially causing production HTTPS failures. You need to identify certificates nearing expiry


import socket 
import ssl
from datetime import datetime, timezone

HOST = "google.com"
PORT = 443

WARNING_DAYS = 30

context = ssl.create_default_context()

try:

    with socket.create_connection(
        (HOST, PORT),
        timeout=10
    ) as connection:

        certificate = ssl_socket.getpeercert()

        expiry_date = datetime.strptime(
            certification["notAfter"],
            "%b %d %H:%M:%S %Y %Z"
        ).replace(tzinfo=timezone.utc)

        current_date = datetime.now(timezone.utc)

        remaining_days = (
            expiry_date - current_date
        ).days

        print(f"Domain: {HOST}")
        print(f"Certificate Expiry: {expiry_date}")
        print(f"Remaining Days: {remaining_days}")

        if remaining_days < 0:
            print("CRITICAL: SSL certificate expired")

        elif remaining_days <= WARNING_DAYS:
            print("WARNING: SSL certificate expiry soon")

        else:
            print("SSL certificate is healthy")

except Exception as error:
    print("SSL certificate check failed:", error)


