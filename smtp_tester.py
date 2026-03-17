import smtplib
import json
import ssl
import sys
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def load_config(config_file='config.json'):
    try:
        with open(config_file, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"❌ Error: {config_file} not found.")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"❌ Error: Failed to parse {config_file}.")
        sys.exit(1)

def send_test_email(config):
    host = config.get('host')
    port = config.get('port')
    user = config.get('user')
    password = config.get('pass')
    recipient = config.get('recipient')

    if not all([host, port, user, password, recipient]):
        print("❌ Error: Missing configuration parameters in config.json.")
        return False

    print(f"🔌 Connecting to SMTP server: {host}:{port}...")

    subject = "SMTP Test Email"
    body = "This is a test email sent by the Python SMTP validator."

    msg = MIMEMultipart()
    msg['From'] = user
    msg['To'] = recipient
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    try:
        context = ssl.create_default_context()
        # Insecure skip verify if needed (not recommended for production but common for testing)
        # context.check_hostname = False
        # context.verify_mode = ssl.CERT_NONE

        if port == 465:
            # SSL/TLS
            print("🔐 Using SSL/TLS...")
            with smtplib.SMTP_SSL(host, port, context=context) as server:
                print("🔑 Authenticating...")
                server.login(user, password)
                print("📤 Sending email...")
                server.send_message(msg)
        else:
            # SMTP or STARTTLS
            print("🔐 Using SMTP/STARTTLS...")
            with smtplib.SMTP(host, port) as server:
                if port in [587, 25]:
                    print("✨ Starting STARTTLS...")
                    server.starttls(context=context)
                
                print("🔑 Authenticating...")
                server.login(user, password)
                print("📤 Sending email...")
                server.send_message(msg)

        print("✅ Test email sent successfully!")
        return True

    except Exception as e:
        print(f"❌ Failed to send email: {e}")
        return False

if __name__ == "__main__":
    config = load_config()
    send_test_email(config)
