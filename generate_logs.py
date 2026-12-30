import random
import datetime
from random import choice

username = ['john', 'mark', 'michael', 'youssef', 'jan']
start_time = datetime.datetime (2026,12,30 ,11,0 ,0)
duration = datetime.timedelta(seconds=20)
current_time = start_time
timestamps = []
new_list = []
ip_address = ["192.168.1.10", "192.168.1.11", "192.168.1.12"]
login_status = ["SUCCESS" , "FAILED"]
for u in range(45):
    timestamps.append(current_time)
    selected_status = random.choice(login_status)
    selected_username = random.choice(username)
    selected_ip = random.choice(ip_address)
    new_list.append(str(current_time)+ " " + selected_username + " " + selected_ip + " " + selected_status)
    current_time = current_time + duration
for q in range(5):
    timestamps.append(current_time)
    selected_status = "FAILED"
    selected_username = "Hamza"
    selected_ip = "192.168.1.60"
    new_list.append(str(current_time)+ " " + selected_username + " " + selected_ip + " " + selected_status)
    current_time = current_time + duration

with open("generated_auth.log", "w") as file:
   for p in new_list:
       file.write(p + "\n")