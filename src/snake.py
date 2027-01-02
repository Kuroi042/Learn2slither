body = [
    (5, 5),  # Head
    (4, 5),
    (3, 5)   # Tail
]
#direction :UPDOWNLEFTRIGHT
#False : normal mvmt , remove the tail
# assumng [(5,5),(5, 6),(5,7)] H=T moving forwad well leads to 5.4 5.5 5.6
class Snake:
    def __init__(self, body):
        # generate a random starting position
        self.body =  body
    def move(self, direction, grow=False):
        head_x,head_y =  self.body[0]
        if grow is False:
            self.body.pop()
        if direction == "UP":
            new_head = (head_x, head_y - 1)
            self.body.insert(0, new_head)
        elif direction == "DOWN":
            new_head = (head_x, head_y + 1)
            self.body.insert(0, new_head)
        elif direction == "LEFT":
            new_head = (head_x - 1, head_y)
            self.body.insert(0, new_head)
        elif direction == "RIGHT":
            new_head = (head_x + 1, head_y)
            self.body.insert(0, new_head)
        return self.body
snk = Snake(body)
print("H",body, "T")
dir = snk.move("UP")
print(dir)
