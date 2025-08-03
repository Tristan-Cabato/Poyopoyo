import random

for days in range(1, 31):
    print(f"Day {days}: ")
    i = 0
    for i in range(1, 5):
        artifactAmount = random.random()
        if artifactAmount < 0.10:
            artifactAmountResult = 4
        elif artifactAmount < 0.50:
            artifactAmountResult = 3
        else:
            artifactAmountResult = 2
        print(f"Run {i}: {artifactAmountResult}")
    print()