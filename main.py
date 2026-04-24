import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication

# Define your SMTP server credentials
smtp_server = 'smtp.gmail.com'
smtp_port = 587
from_email = 'your_email@gmail.com'
password = 'your_password'

# Define the recipient's email
to_email = 'recipient_email@example.com'

# Set up the email content
message = MIMEMultipart()
message['From'] = from_email
message['To'] = to_email
message['Subject'] = 'Hello, this is a test email'
body = 'Dear {recipient},

This is a test email sent using Python.

Best regards,
{sender}.'.format(recipient=to_email, sender=from_email)
mime_text = MIMEText(body)
mime_text['Content-Type'] = 'text/plain; charset=utf-8'
message.attach(mime_text)

# Send the email
server = smtplib.SMTP(smtp_server, smtp_port)
server.starttls()
server.login(from_email, password)
server.sendmail(from_email, to_email, message.as_string())
server.quit()
print('Email sent successfully.')