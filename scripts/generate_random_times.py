import random, datetime

# Set the current time in Asia/Tokyo
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))

# Generate random times for slot A and slot B
while True:
    time_a = (now + datetime.timedelta(minutes=random.randint(90, 1320))).time()
    time_b = (now + datetime.timedelta(minutes=random.randint(90, 1320))).time()
    if abs((time_a.hour * 60 + time_a.minute) - (time_b.hour * 60 + time_b.minute)) >= 45:
        break

# Print the generated times
print(f'Slot A: {time_a}')
print(f'Slot B: {time_b}')

# Save the plan date and times to .engine_state.json
plan_date = now.strftime('%Y-%m-%d')
slot_a_time = time_a.strftime('%H:%M')
slot_b_time = time_b.strftime('%H:%M')
slot_a_done = False
slot_b_done = False

# Write the plan to .engine_state.json
import json
with open('/Users/gengar_chan/smart-kurashi/scripts/.engine_state.json', 'w') as f:
    json.dump({
        'plan_date': plan_date,
        'slot_a_time': slot_a_time,
        'slot_b_time': slot_b_time,
        'slot_a_done': slot_a_done,
        'slot_b_done': slot_b_done
    }, f, indent=4)