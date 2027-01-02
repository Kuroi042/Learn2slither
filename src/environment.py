import numpy as np
BOARD_WIDTH =10
class Environment:
    def __init__(self):
        rng =  np.random.default_rng()
        self.headx, self.heady = 0, 0
        orientation = rng.integers(0, 2) #0->horizontal , 1->vertical


        if orientation ==1:
            print("vertical")
            while(self.heady<2): #intil selfheady >2
                point = rng.integers(0 ,BOARD_WIDTH, size=2)
                self.headx, self.heady = point

            self.body_x , self.body_y = [int(self.headx)  , int(self.heady-1)]
            self.tail_x , self.tail_y =  [int(self.body_x), int(self.body_y-1)]
        else :
            print("horizontal")
            while(self.headx<2): #intil selfheady >2
                            point = rng.integers(0 ,BOARD_WIDTH, size=2)
                            self.headx, self.heady = point
            self.body_x , self.body_y = [int(self.headx-1)  , int(self.heady)]
            self.tail_x , self.tail_y =  [int(self.body_x-1), int(self.body_y)]


env = Environment()
print(env.headx, env.heady)
print(env.body_x, env.body_y)
print(env.tail_x, env.tail_y)

        