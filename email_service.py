import smtplib
from email.mime.text import MIMEText


def send_email(receiver_email, message):

    sender_email = "dinobhai124@gmail.com"
    app_password = "ypmtxmaxgpexmxky"

    msg = MIMEText(message)

    msg["Subject"] = "Student Notification"
    msg["From"] = sender_email
    msg["To"] = receiver_email

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()

    server.login(sender_email, app_password)

    server.send_message(msg)

    server.quit()

    print("Email Sent Successfully")