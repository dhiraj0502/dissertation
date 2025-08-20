import smtplib
import pandas as pd
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# CONFIG (replace with GitHub secrets in Actions)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "your_email@gmail.com"
RECEIVER_EMAIL = "your_email@gmail.com"
APP_PASSWORD = "your_app_password"  # Use Gmail App Password

def send_incidents():
    df = pd.read_csv("incident_reports.csv")
    if df.empty:
        print("No incidents found. Skipping email.")
        return

    # Build HTML table
    table_html = """
    <html>
    <body>
    <h2>🚨 Incident Report (LogBERT Pipeline)</h2>
    <table border="1" cellpadding="6" cellspacing="0" style="border-collapse: collapse;">
      <tr style="background-color: #f2f2f2;">
        <th>PID</th>
        <th>Root Cause</th>
        <th>Timestamp</th>
      </tr>
    """
    for _, row in df.iterrows():
        table_html += f"""
        <tr>
          <td>{row['PID']}</td>
          <td>{row['RootCause']}</td>
          <td>{row['Timestamp']}</td>
        </tr>
        """
    table_html += """
    </table>
    <br>
    <p>-- Automated LogBERT Incident Detection</p>
    </body>
    </html>
    """

    # Compose email
    msg = MIMEMultipart("alternative")
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL
    msg["Subject"] = "🚨 New Incident Report from LogBERT Pipeline"
    msg.attach(MIMEText(table_html, "html"))

    # Send email
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())

    print("Incident email sent successfully!")

if __name__ == "__main__":
    send_incidents()
