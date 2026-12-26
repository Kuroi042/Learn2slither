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
best= max(table , key = table.get)
print(best)