import time

animasi = [".", "..", "...", "..."]

for _ in range(50):
    for i in range(len(animasi)):
        print(f"\rLoading{animasi[i]}", end="")
        time.sleep(0.3)
    print("\r" + " " * 20, end="\r")
print("\r" + " " * 20, end="\r")