import json
import datetime
import os
from dateutil.tz import tzlocal

state_file = "/Users/gengar_chan/smart-kurashi/scripts/.engine_state.json"
config_file = "/Users/gengar_chan/Documents/AI_Vault/Projects/Smart_Kurashi/Cron_Job_Configuration.md"

with open(state_file, "r") as f:
    state = json.load(f)
today = datetime.datetime.now(tzlocal()).strftime("%Y-%m-%d")
current_time = datetime.datetime.now(tzlocal()).strftime("%H:%M")

if "plan_date" not in state or state["plan_date"] != today:
    print("[CRITICAL] No plan for today, regenerating...")
    exit(1)

if state["slot_a_done"] and state["slot_b_done"]:
    print("[CRITICAL] Both slots completed, nothing to do today.")
    exit(0)

slot_a_due = datetime.datetime.strptime(state["slot_a_time"], "%H:%M") <= datetime.datetime.strptime(current_time, "%H:%M") and not state["slot_a_done"] and datetime.datetime.strptime(current_time, "%H:%M") <= datetime.datetime.strptime("22:00", "%H:%M")
slot_b_due = datetime.datetime.strptime(state["slot_b_time"], "%H:%M") <= datetime.datetime.strptime(current_time, "%H:%M") and not state["slot_b_done"] and datetime.datetime.strptime(current_time, "%H:%M") <= datetime.datetime.strptime("22:00", "%H:%M")

if not slot_a_due and not slot_b_due:
    print("[CRITICAL] No slots due today, exiting...")
    exit(0)

if slot_a_due:
    print("[INFO] Slot A due, starting pipeline...")

if slot_b_due:
    print("[INFO] Slot B due, starting pipeline...")