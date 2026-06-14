import os
import time

folder_to_watch = "."

print("File Access Logger Started...")
print("Monitoring folder:", os.path.abspath(folder_to_watch))

before = dict([(f, None) for f in os.listdir(folder_to_watch)])

while True:
    time.sleep(2)

    after = dict([(f, None) for f in os.listdir(folder_to_watch)])

    added = [f for f in after if f not in before]
    removed = [f for f in before if f not in after]

    for f in added:
        log = f"[CREATED] {f} - {time.ctime()}"
        print(log)
        with open("access_log.txt", "a") as file:
            file.write(log + "\n")

    for f in removed:
        log = f"[DELETED] {f} - {time.ctime()}"
        print(log)
        with open("access_log.txt", "a") as file:
            file.write(log + "\n")

    before = after