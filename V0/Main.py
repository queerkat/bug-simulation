import random
#-----------
bugList = []
class bug():
    def __init__(self, positionY, positionX, name, hunger):
        self.position = [int(positionY), int(positionX)]
        self.name = name
        self.MapIndex(self.position, self.name)
        self.hunger = int(hunger)
    def MapIndex(self, position, name):
        if Map[position[0]][position[1]] == 0:
            Map[position[0]][position[1]] = name
    def Move(self, moveY, moveX):
        if self.hunger >= 0 and stayOnTheMap(self.position, moveY, moveX) == True:
            if Map[self.position[0] + moveY][self.position[1] + moveX] == 0:
                Map[self.position[0]][self.position[1]] = 0
                self.position[0] += moveY
                self.position[1] += moveX
                Map[self.position[0]][self.position[1]] = self.name
                self.CheckForFood()
    def tickHunger(self):
        self.hunger -= 1
        if self.hunger < 0:
            Map[self.position[0]][self.position[1]] = "food"
            print(self.name + ":", "Dead")
            try:
                bugList.remove(self.name)
            except ValueError:
                pass
    def CheckForFood(self):
        for a in range(3):
            for b in range(3):
                if (self.position[1] + b - 1) >= 0 and (self.position[0] + a - 1) >= 0:
                    if Map[self.position[0] + a - 1][self.position[1] + b - 1] == "food":
                        print(self.name + ":", "FOOD")
                        self.hunger += 1
                        Map[self.position[0] + a - 1][self.position[1] + b - 1] = 0
    def moveDirection(self):
        temp1 = index2D(Map, "food")
        distanceTable = []
        distanceTableX = []
        distanceTableY = []
        try:
            for i in range(len(temp1)):
                temp2 = temp1[i]
                distanceTableY.append(self.position[0] - temp2[0])
                distanceTableX.append(self.position[1] - temp2[1])
                distanceTable.append(distanceTableY[i] + distanceTableX[i])
        except IndexError:
            pass
        temp3 = min(distanceTable)
        temp4 = temp1.index(temp3)
        moveComp =[]
        if distanceTableY > 0:
            moveComp.append(-1)
        elif distanceTableY == 0:
            moveComp.append(0)
        else:
            moveComp.append(1)
        if distanceTableX > 0:
            moveComp.append(-1)
        elif distanceTableX == 0:
            moveComp.append(0)
        else:
            moveComp.append(1)
        return moveComp        
    def mainLoop(self):
        if self.hunger >= 0:
            temp = self.moveDirection()
            self.Move(temp[0], temp[1])
            self.CheckForFood()
            self.tickHunger()
        
#----------

def index2D(Arr, goal):
    found = []
    for i in range(len(Arr)):
        for a in range(len(Arr)):
            if Arr[i][a] == goal:
                found.append([i, a])
    return found
def stayOnTheMap(position, moveY, moveX):
    try:
        Map[position[0] + moveY][position[1] + moveX]
        return True
    except IndexError:
        return False
def food(position):
    if Map[position[0]][position[1]] == 0:
        Map[position[0]][position[1]] = "food"
    else:
        return 0
def create2DArray(column, row, initialVal=0):
    return [[initialVal] * column for i in range(row)]
def printMap(Map):
    for i in range(len(Map)):
        print(Map[i])
    print()
def randomCoords(Arr):
    temp = random.randint(0, len(Arr) - 1)
    return [temp, random.randint(0, len(Arr[temp]) - 1)]
def spawnFood(attempts = 0):
    temp = randomCoords(Map)
    #print(temp)
    if food(temp) == 0 and attempts <= 15:
        spawnFood(attempts + 1)
def menu(text):
    menuchoice = input(text)
    if menuchoice.upper() != "Y":
        return False
    else:
        return True
def createBugs():
    createMoreBugs = True
    temp1 = []
    temp2 = []
    temp3 = []
    temp4 = []
    while createMoreBugs == True:
        temp1.append(input("Y coordinate"))
        temp2.append(input("X coordinate"))
        temp3.append(input("name"))
        temp4.append(input("hunger"))
        createMoreBugs = menu("Make more bugs? (Y or N)")
    return [bug(temp1, temp2, temp3, temp4) for temp1, temp2, temp3, temp4 in zip(temp1, temp2, temp3, temp4)]
    
#----------
Map = create2DArray(10,10)

bugList = createBugs()

RunSim = True

while RunSim == True:
    spawnFood()
    #print(bugList)
    for i in range(len(bugList)):
        bugList[i].mainLoop()
    #end 
    printMap(Map)
    RunSim = menu("Would you like to continue? (Y/N)")
print(bugList)
