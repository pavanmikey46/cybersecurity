import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import random  #manaulyy added 
#import smtmlib
#import smtplib as s
#from email.mime.text import MIMEText
# Email configuration
smtp_server = "smtp.gmail.com"
port = 587
sender_email = "pavanhs811@gmail.com"
receiver_email = input("Enter Receiver Email Id") #keerthisri20393@gmail.com
password = "opvo zqdn ghsy pqin"  # Use App Password if 2FA is enabled

# Create the email content

otp=random.randint(100000,999999)

subject = "OTP for Test Mail"
body=f"otp sent {otp}" #using fstring just create a varaibale and call the random fun and store it in the body using f string ex:{otp}

msg = MIMEMultipart()
msg['From'] = sender_email
msg['To'] = receiver_email
msg['Subject'] = subject
msg.attach(MIMEText(body, 'plain'))

try:
    # Set up the server
    server = smtplib.SMTP(smtp_server, port)
    server.starttls()  # Upgrade the connection to secure
    server.login(sender_email, password)
    # Send the email
    server.send_message(msg)
    print("OPT HAS  sent successfully!")
except Exception as e:
    print(f"Error: {e}")
finally:
    server.quit()