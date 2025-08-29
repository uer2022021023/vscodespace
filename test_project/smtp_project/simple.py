import smtplib
from email.mime.text import MIMEText
from email.header import Header

# form another email addres to send email
mail_host = "smtp.example.com"
mail_user = "user"
mail_pass = "pass"


sender = 'chao@qq.com'
receriver = ['xxxx.@qq.com']

message = MIMEText('Python email test', 'plain', 'utf-8')
message['From'] = Header("chao", 'utf-8')
message['To'] = Header("test", 'utf-8')

subject = 'Python SMTP email test'
message['Subject'] = Header(subject, 'utf-8')

try:
    smtpObj = smtplib.SMTP()
    smtpObj.connect(mail_host, 25)    # 25 is SMTP port
    smtpObj.login(mail_user,mail_pass)
    smtpObj.sendmail(sender, receriver, message.as_string())
    print("Email sent successfully")
except smtplib.SMTPException as e:
    print("Error: unable to send email", e)

    