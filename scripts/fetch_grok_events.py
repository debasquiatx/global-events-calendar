import requests
import icalendar
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

def fetch_grok_events(api_url):
    response = requests.get(api_url)
    if response.status_code == 200:
        return response.json()  # Assuming the API returns a JSON response with event details
    else:
        raise Exception("Failed to fetch events from Grok API.")

def update_ics_file(events, ics_file_path):
    cal = icalendar.Calendar()
    for event in events:
        event_ical = icalendar.Event()
        event_ical.add('summary', event['summary'])  # Change according to the API response structure
        event_ical.add('dtstart', icalendar.vDatetime(event['start_time']))  # Adjust the key names as per the response
        event_ical.add('dtend', icalendar.vDatetime(event['end_time']))  # Adjust the key names
        cal.add_component(event_ical)
    
    with open(ics_file_path, 'wb') as f:
        f.write(cal.to_ical())

def send_email_notification(email, subject, body):
    sender_email = "your_email@gmail.com"
    password = "your_password"  # Consider using environment variables for security

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(sender_email, password)
    server.send_message(msg)
    server.quit()

if __name__ == "__main__":
    api_url = "https://api.example.com/grok_events"  # Replace with the actual API URL
    ics_file_path = "path_to_your_calendar.ics"  # Adjust the path as needed

    try:
        events = fetch_grok_events(api_url)
        update_ics_file(events, ics_file_path)
        send_email_notification("xavier.debasquiat@gmail.com", "Calendar Updated", "Your calendar has been updated with the latest events.")
    except Exception as e:
        print(f"An error occurred: {e}")
