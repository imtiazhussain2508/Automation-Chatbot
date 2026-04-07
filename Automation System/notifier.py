import smtplib

def send_alert():
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login("your_email@gmail.com", "your_password")

        message = "Subject: Slot Alert\n\nSlot available! Jaldi check karo."
        server.sendmail("your_email@gmail.com", "gulfjobs300@gmail.com", message)

        server.quit()
        print("Alert sent!")
    except:
        print("Error sending email")