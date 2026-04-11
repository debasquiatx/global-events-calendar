import requests
import icalendar
import smtplib
from email.mime.text import MIMEText

# Configuration for Grok API
grok_api_url = 'https://api.grok.example/events'

# Email configuration
sender_email = 'your_email@example.com'
receiver_email = 'xavier.debasquiat@gmail.com'
smtp_server = 'smtp.example.com'
smtp_port = 587
smtp_username = 'your_email@example.com'
smtp_password = 'your_email_password'

def fetch_events():
    response = requests.get(grok_api_url)
    if response.status_code == 200:
        return response.json()
    else:
        print('Failed to fetch events')
        return []

def create_ics(events):
    cal = icalendar.Calendar()
    for event in events:
        ical_event = icalendar.Event()
        ical_event.add('summary', event['summary'])
        ical_event.add('dtstart', icalendar.vDatetime(event['start']))
        ical_event.add('dtend', icalendar.vDatetime(event['end']))
        cal.add_component(ical_event)
    return cal.to_ical()

def send_email(ics_content):
    msg = MIMEText(ics_content.decode('utf-8'))
    msg['Subject'] = 'Upcoming Events'
    msg['From'] = sender_email
    msg['To'] = receiver_email

    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(smtp_username, smtp_password)
        server.sendmail(sender_email, receiver_email, msg.as_string())

if __name__ == '__main__':
    events = fetch_events()
    if events:
        ics_content = create_ics(events)
        send_email(ics_content)