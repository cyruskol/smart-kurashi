import json
import datetime
import random

def generate_random_time(min_hour, max_hour):
    hour = random.randint(min_hour, max_hour)
    minute = random.randint(0, 59)
    return f"{hour:02d}:{minute:02d}"

# Generate slot A and slot B times
slot_a_time = generate_random_time(9, 21)
slot_b_time = generate_random_time(9, 21)

# Ensure slot A and slot B times are at least 45 minutes apart
while datetime.datetime.strptime(slot_a_time, '%H:%M') + datetime.timedelta(minutes=45) < datetime.datetime.strptime(slot_b_time, '%H:%M'):
    slot_b_time = generate_random_time(9, 21)

# Save to .engine_state.json
with open('/Users/gengar_chan/smart-kurashi/scripts/.engine_state.json', 'w') as f:
    json.dump({
        "plan_date": datetime.datetime.utcnow().strftime('%Y-%m-%d'),
        "slot_a_time": slot_a_time,
        "slot_b_time": slot_b_time,
        "slot_a_done": False,
        "slot_b_done": False
    }, f, indent=4)

# Read back the file to verify
with open('/Users/gengar_chan/smart-kurashi/scripts/.engine_state.json', 'r') as f:
    print(f.read())
