import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
#email configuration


def send_email(to_whom,subject,message):
    sender_mail="hajisk89999@gmail.com"
    sender_pass="Izpldsbeoekaoqeq"
    receiver_mail = to_whom
    subject= "test email from python bot"
    message ="this is a email sent from python"
    try:
        msg =MIMEMultipart()
        msg['From'] =sender_mail
        msg["To"]= receiver_mail
        msg["Subject"] = subject
        msg.attach(MIMEText (message, 'plain'))
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(sender_mail, sender_pass)
            server.sendmail(sender_mail, receiver_mail, msg.as_string())
            print("email sent succesfully")
    except Exception as e:
        print(f'Error: {e}')

