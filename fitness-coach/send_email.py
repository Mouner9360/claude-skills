import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email import encoders

file_path = os.path.expanduser("~/Desktop/Mark_Diet_Plan_Week2.pptx")

msg = MIMEMultipart()
msg['From'] = 'markmounir936@gmail.com'
msg['To'] = 'markmounir936@gmail.com'
msg['Subject'] = 'Your Week 2 Diet Plan (May 26 - June 1) - Cutting Phase'

body = """Hey Mark!

Here's your Week 2 diet plan attached as a PowerPoint presentation.

Quick summary:
- 4 meals/day: Breakfast + Lunch + Greek Yogurt Snack + Dinner + Shake
- Mon-Tue: Leftover days (using Week 1 leftovers)
- Wed-Sun: Fresh ingredients (mid-week prep Wednesday evening)
- No morning cooking — overnight oats or microwave reheat only
- Shopping total: ~$84 (saving $36 under budget!)
- Next check-in: Monday, June 1st

Don't forget to grab a scale this week!

Stay consistent,
Your Fitness Coach
"""

msg.attach(MIMEText(body, 'plain'))

with open(file_path, 'rb') as f:
    part = MIMEBase('application', 'octet-stream')
    part.set_payload(f.read())
    encoders.encode_base64(part)
    part.add_header('Content-Disposition', f'attachment; filename="Mark_Diet_Plan_Week2.pptx"')
    msg.attach(part)

try:
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    # Try app password from environment
    app_password = os.environ.get('GMAIL_APP_PASSWORD', '')
    if app_password:
        server.login('markmounir936@gmail.com', app_password)
        server.send_message(msg)
        server.quit()
        print("Email sent successfully!")
    else:
        server.quit()
        print("NO_APP_PASSWORD: Gmail app password not found in environment. File saved to Desktop instead.")
except Exception as e:
    print(f"Email failed: {e}")
    print(f"File is saved at: {file_path}")
