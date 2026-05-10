import pywhatkit
from datetime import datetime, timedelta

now = datetime.now()
send_time = now + timedelta(minutes=2)
print(f"Scheduling message for {send_time.hour:02d}:{send_time.minute:02d}...")
pywhatkit.sendwhatmsg("+243891175527", "salut exauce ! C'est python", send_time.hour, send_time.minute)
