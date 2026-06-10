import math, time, os

w, h = 80, 24
t = 0.0

while True:
    os.system("cls" if os.name == "nt" else "clear")
    for y in range(h):
        line = ""
        for x in range(w):
            v = math.sin(x * 0.15 + t) + math.cos(y * 0.2 + t * 1.5)
            line += " .:-=+*#%@"[int((v + 2) * 2.4)]
        print(line)
    print("OLDSKOOL PYTHON DEMO")
    time.sleep(0.03)
    t += 0.1