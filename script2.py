import time

for i in range(1, 11):
    with open("/data/shared.txt", "a") as f:
        f.write(f"Script 2 wrote: {i}\n")
    print(f"Script 2 wrote: {i}")
    time.sleep(3)
