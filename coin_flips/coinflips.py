import random

def biased_coin(p):
    if random.random() < p:
        return 1
    else: 
        return 0

def coin_flip():
    if random.random() < 0.5:
        return 0
    else:
        return 1




results = []

for i in range(1000000):
    results.append(biased_coin(0.6))

print(sum(results) / len(results))
