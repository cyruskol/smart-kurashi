import random
import json
from datetime import datetime, timedelta

# Define the time range
start_time = datetime.strptime('09:00', '%H:%M')
end_time = datetime.strptime('22:00', '%H:%M')

# Generate the first random time
slot_a_time = start_time + (end_time - start_time) * random.random()
slot_a_time_str = slot_a_time.strftime('%H:%M')

# Generate the second random time, ensuring it is at least 45 minutes apart
slot_b_time = slot_a_time + timedelta(minutes=random.randint(45, 135))
slot_b_time_str = slot_b_time.strftime('%H:%M')

# Ensure slot_b_time is within the end_time
if slot_b_time > end_time:
    slot_b_time = end_time
    slot_b_time_str = end_time.strftime('%H:%M')

# Update the engine state file
engine_state = {
    "plan_date": datetime.now().strftime('%Y-%m-%d'),
    "slot_a_time": slot_a_time_str,
    "slot_b_time": slot_b_time_str,
    "slot_a_done": False,
    "slot_b_done": False
}

with open('/Users/gengar_chan/smart-kurashi/scripts/.engine_state.json', 'w') as file:
    json.dump(engine_state, file, indent=2)

print(f'Slot A Time: {slot_a_time_str}')
print(f'Slot B Time: {slot_b_time_str}')