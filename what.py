import random

def banBang():
    russianRoulette = random.random()
    if russianRoulette < 0.001:
        print(f"Lost at attempt: {attempt}")
        quit()

for attempt in range(10000):
    banBang()