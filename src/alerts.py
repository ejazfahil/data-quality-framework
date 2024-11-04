"""Email alert 2024-11-04"""
import smtplib,os
from email.mime.text import MIMEText
def send_alert(subject:str,body:str,to:str="data-team@company.com"):
    msg=MIMEText(body)
    msg["Subject"]=subject; msg["From"]="dq-bot@company.com"; msg["To"]=to
    with smtplib.SMTP(os.environ.get("SMTP_HOST","localhost"),587) as s:
        s.ehlo(); s.starttls()
        s.login(os.environ.get("SMTP_USER",""),os.environ.get("SMTP_PASS",""))
        s.sendmail(msg["From"],[to],msg.as_string())
