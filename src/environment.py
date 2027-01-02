import numpy as np
BOARD_WIDTH =10
BOARD_HEIGHT = 10
class Environment:
    def __init__(self):
        rng =  np.random.default_rng()
        self.headx, self.heady = 0, 0
        orientationVH = rng.integers(0, 2) #0->horizontal , 1->vertical
        orientationLR =  rng.integers(0,2) #0->left, 1->right

        if orientationVH ==1:
            if orientationLR ==0:#vertical up
                print("vertical up")
                while self.heady < 2:
                    point = rng.integers(0, BOARD_WIDTH, size=2)
                    self.headx, self.heady = point
                self.body_x , self.body_y = [int(self.headx)  , int(self.heady-1)]
                self.tail_x , self.tail_y =  [int(self.body_x), int(self.body_y-1)]
            if orientationLR ==1:#vertical down
                print("vertical down") #body extented Up]

                while(self.heady > BOARD_HEIGHT - 3): #intil selfheady >2
                    point = rng.integers(0 ,BOARD_WIDTH, size=2)
                    self.headx, self.heady = point
                print("vertical down")
                self.body_x , self.body_y = [int(self.headx)  , int(self.heady+1)]
                self.tail_x , self.tail_y =  [int(self.body_x), int(self.body_y+1)]


        elif orientationVH ==0 : #horizontal 
            if orientationLR ==0:
                print("horizontal left")
                while(self.headx<2):
                    point = rng.integers(0 ,BOARD_WIDTH, size=2)
                    self.headx, self.heady = point
                        
                self.body_x , self.body_y = [int(self.headx-1)  , int(self.heady)]
                self.tail_x , self.tail_y =  [int(self.body_x-1), int(self.body_y)]
            else: #means head right
                print("horizontal right")
                while(self.headx > BOARD_WIDTH -3):
                        point = rng.integers(0 ,BOARD_WIDTH, size=2)
                        self.headx, self.heady = point
                self.body_x , self.body_y = [int(self.headx+1)  , int(self.heady)]
                self.tail_x , self.tail_y =  [int(self.body_x+1), int(self.body_y)]
            
        self.body = [
            (int(self.headx), int(self.heady)),(self.body_x, self.body_y),(self.tail_x, self.tail_y)]

env = Environment()
print("head")
print(env.headx, env.heady)
print(env.body_x, env.body_y)
print(env.tail_x, env.tail_y)
print("tail")

        