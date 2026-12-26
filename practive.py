import numpy as np
q_table = {
    "state_A": {
        "up": 10,
        "right": 2,
        "down": -5,
        "left": 1
    },
    "state_B": {
        "up": -3,
        "right": 8,
        "down": 2,
        "left": 0
    }
}

state  =  "state_B"
table  = q_table[state]
# best= max(table , key = table.get)
# print(best)

arr = np.array([1,2,3,4])
rng  =  np.random.default_rng(seed=42)
x =  rng.random(10)
print(len(x))
ep = 0.2
i = 0
for i in x:
    if i <ep:
        print(i, "exploration")
    else:
        print(i,"exploitation")
