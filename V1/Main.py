import random
import tkinter as tk
from tkinter import ttk
#-----------
bugList = []
bugCount = 0
class bug():
    def __init__(self, positionY, positionX, name, hunger, metabolism = 2, spawnLimit = 9, hungerGain = 3):
        self.position = [int(positionY), int(positionX)]
        self.name = name
        self.MapIndex(self.position, self.name)
        self.hunger = int(hunger)
        self.moveAttempts = 0
        self.metabolism = metabolism
        self.spawnLimit = spawnLimit
        self.hungerGain = hungerGain
    def MapIndex(self, position, name):
        if Map[position[0]][position[1]] == 0:
            Map[position[0]][position[1]] = name
    def Move(self, moveY, moveX):
        if self.hunger >= 0 and stayOnTheMap(self.position, moveY, moveX) == True:
            self.CheckForFood()
            if Map[self.position[0] + moveY][self.position[1] + moveX] == 0:
                Map[self.position[0]][self.position[1]] = 0
                self.position[0] += moveY
                self.position[1] += moveX
                Map[self.position[0]][self.position[1]] = self.name
                self.CheckForFood()
            else:
                if self.moveAttempts < 3:
                    try:
                        self.Move(random.randint(-1, 1), random.randint(-1,1))
                        self.moveAttempts +=1
                    except RecursionError:
                        pass
                else:
                    self.moveAttempts = 0
    def tickHunger(self):
        self.hunger -= self.metabolism
        if self.hunger < 0:
            Map[self.position[0]][self.position[1]] = "food"
            print(self.name + ":", "Dead")
            try:
                bugList.remove(self)
            except ValueError:
                pass
    def CheckForFood(self):
        for a in range(3):
            for b in range(3):
                if (self.position[1] + b - 1) >= 0 and (self.position[0] + a - 1) >= 0:
                    try:
                        if Map[self.position[0] + a - 1][self.position[1] + b - 1] == "food":
                            print(self.name + ":", "FOOD")
                            self.hunger += self.hungerGain
                            Map[self.position[0] + a - 1][self.position[1] + b - 1] = 0
                    except IndexError:
                        pass
    def moveDirection(self):
        temp1 = index2D(Map, "food")
        distanceTable = []
        distanceTableX = []
        distanceTableY = []
        try:
            for i in range(len(temp1)):
                temp2 = temp1[i]
                distanceTableY.append(temp2[0] - self.position[0])
                distanceTableX.append(temp2[1] - self.position[1])
                distanceTable.append(abs(distanceTableY[i]) + abs(distanceTableX[i]))
        except IndexError:
            pass
        try:
            temp3 = distanceTable.index(min(distanceTable, key=abs))
            moveComp =[]
            if distanceTableY[temp3] > 0:
                moveComp.append(1)
            elif distanceTableY[temp3] == 0:
                moveComp.append(0)
            else:
                moveComp.append(-1)
            if distanceTableX[temp3] > 0:
                moveComp.append(1)
            elif distanceTableX[temp3] == 0:
                moveComp.append(0)
            else:
                moveComp.append(-1)
            return moveComp
        except ValueError:
            pass
    def overcrowding(self):
        crowd = 0
        for a in range(3):
            for b in range (3):
                if Map[self.position[0] + a - 1][self.position[1] + b - 1] != 0 and Map[self.position[0] + a - 1][self.position[1] + b - 1] != "Tree":
                    crowd += 1
        if crowd >= 5:
            try:
                bugList.remove(self)
            except ValueError:
                pass
            Map[self.position[0]][self.position[1]] = 0
            Village([self.position[0]], [self.position[1]])
    def mainLoop(self):
        self.moveAttempts = 0
        if self.hunger >= 0:
            temp = self.moveDirection()
            try:
                self.Move(temp[0], temp[1])
            except TypeError:
                self.Move(random.randint(-1, 1), random.randint(-1, 1))
            self.CheckForFood()
            self.overcrowding()
            self.tickHunger()
            if self.hunger >= self.spawnLimit:
                #i honestly dont want to know if theres an easier way to do this
                self.hunger -= 1
                global bugCount
                bugCount += 1
                temp1, temp2, temp3, temp4, temp5, temp6, temp7 = ([] for i in range (7))
                for a in range(3):
                    for b in range(3):
                        try:
                            if Map[self.position[0] + a - 1][self.position[1] + b - 1] == 0:
                                temp1.append(self.position[0] + a - 1)
                                temp2.append(self.position[1] + b - 1)
                        except IndexError:
                            pass
                temp3.append(f"bug{bugCount}")
                temp4.append(3)
                temp5.append((self.metabolism * (random.randint(1, 20)/ 10)))
                temp6.append(self.spawnLimit + random.randint(-1, 1))
                temp7.append((self.hungerGain * (random.randint(1, 20)/ 10)))
                bugList.append(bug(temp1[0], temp2[0], temp3[0], temp4[0], temp5[0], temp6[0], temp7[0]))
        else: return "dead"
#-----------------     
class Tree():
    def __init__(self, positionY, positionX):
        self.position = [int(positionY), int(positionX)]
        Map[int(positionY)][int(positionX)] = "tree"
    def createFood(self):
        for a in range(3):
            for b in range(3):
                try:    
                    if Map[self.position[0] + a - 1][self.position[1] + b - 1] == 0:
                        if random.randint(1,8) == 2:
                            Map[self.position[0] + a - 1][self.position[1] + b - 1] = "food"
                except IndexError:
                    pass
#-------------
class commands():
    def __init__(self, root):
        self.root = root
    def step(self):
        return True
    def mainLoopCode(self):
        a = 0
        
        if treeList == []:
            spawnFood()
        else:
            for i in range(len(treeList)):
                treeList[i].createFood()
        for i in range(len(bugList)):
            try:
                bugList[i].mainLoop()
            except IndexError:
                a += 1
                try:
                    if i >= a:
                        bugList[i - a].mainLoop()  
                except IndexError:
                    pass
        clear_screen_from_map()
        self.print_map_to_screen(Map, self.root)
    def print_map_to_screen(self, Map):
        columnSwitch = 1
        
        for a in range(len(Map)):
            Root.rowconfigure(a, weight = 3)
            for b in range(len(Map[a])):
                y=0
                if Map[a][b] == 0:
                    if columnSwitch == 1:
                        y = tk.Label(Root, text="000", bg = "grey", fg = "grey")
                        y.grid(column=b, row=a+1)
                    else:
                        y = tk.Label(Root, text="000", bg = "white", fg = "white")
                        y.grid(column=b, row=a+1)
                elif Map[a][b] == "tree":
                    y = tk.Label(Root, text="000", bg = "green", fg = "green")
                    y.grid(column=b, row=a+1)
                elif Map[a][b] == "food":
                    y = tk.Label(Root, text="000", bg = "red", fg = "red")
                    y.grid(column=b, row=a+1)
                elif Map[a][b] == "village":
                    y = tk.Label(Root, text="000", bg = "brown", fg = "brown")
                    y.grid(column=b, row=a+1)
                else:
                    y = tk.Label(Root, text="000", bg = "black", fg = "black")
                    y.grid(column=b, row=a+1)
                screenElements.append(y)
                Root.columnconfigure(b, weight=3, uniform="column")
                Root.rowconfigure(a+1, weight=3, uniform="column")
                columnSwitch *= -1
            
            columnSwitch *= -1      
#----------
class Village():
    def __init__(self, positionsX, positionsY):
        self.positionsX = positionsX
        self.positionsY = positionsY
        self.initialPosition = [self.positionsX[0], self.positionsY[0]]
    def MapIndex(self):
        Map[self.initialPosition[0]][self.initialPosition[1]] = "village"
    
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
def createTrees():
    createTrees = input("create Trees? (Y/N)")
    temp1 = []
    temp2 = []
    while createTrees.upper() == "Y":
        temp1.append(int(input("Y coordinate")))
        temp2.append(int(input("X coordinate")))
        createTrees = input("create more Trees? (Y/N)")
    return [Tree(temp1, temp2) for temp1, temp2 in zip(temp1, temp2)]
def clear_screen_from_map():
    for i in range(len(screenElements)):
        screenElements[i].destroy()
def BugCreationArray():
    global bugCount
    global BugCountLabelno
    bugCount += 1
    BugYin = BugInputY.get()
    BugXin = BugInputX.get()
    BugHungerin = BugInputHunger.get()
    BCy.append(BugYin)
    BCx.append(BugXin)
    BCcount.append(f"bug{bugCount}")
    BChunger.append(BugHungerin)
    BugCountLabelno.destroy()
    BugCountLabelno = tk.Label(bugSetup, text = bugCount)
    BugCountLabelno.grid(column = 1,row = 6)
def finishBugCreation():
    global bugList
    global BCy
    global BCx
    global BCcount
    global BChunger
    bugList = [bug(BCy, BCx, BCcount, BChunger) for BCy, BCx, BCcount, BChunger in zip(BCy, BCx, BCcount, BChunger)]
    bugSetup.destroy()
def finishMapCreation():
    global Map
    MapXSize = MapXin.get()
    MapYSize = MapYin.get()
    Map = create2DArray(MapXSize,MapYSize)
    mapSetup.destroy()
def TreeCreationArray():
    global TreeCount
    global TreeCountLabelno
    TreeCount += 1
    TreeYin = TreeInputY.get()
    TreeXin = TreeInputX.get()
    TCy.append(TreeYin)
    TCx.append(TreeXin)
    TCcount.append(f"tree{TreeCount}")
    TreeCountLabelno.destroy()
    TreeCountLabelno = tk.Label(TreeSetup, text = TreeCount)
    TreeCountLabelno.grid(column = 1,row = 6)
def finishTreeCreation():
    global treeList
    global TCy
    global TCx
    global TCcount
    treeList = [Tree(TCy, TCx) for TCy, TCx in zip(TCy, TCx)]
    TreeSetup.destroy()



#----------
bugCount = 0
TreeCount = 0
# creating bugs, do not touch! (i ignored this ngl)
#I know its called bugsetup but ima also add trees to it :P
#add inpu vali

mapSetup = tk.Tk()
mapSetup.grid_columnconfigure((0,1,2), weight=1, uniform="column")
MapXin = tk.IntVar()
MapYin = tk.IntVar()

MapLabelX = tk.Label(mapSetup, text = "Map X Length:")
MapLabelX.grid(column = 0,row = 0)
MapInputX = tk.Entry(mapSetup, textvariable = MapXin)
MapInputX.grid(column = 1,row = 0)

MapLabelY = tk.Label(mapSetup, text = "Map Y Length:")
MapLabelY.grid(column = 0,row = 1)
MapInputY = tk.Entry(mapSetup, textvariable = MapYin)
MapInputY.grid(column = 1,row = 1)

mapFinishedButton = ttk.Button(text="Finished", command = finishMapCreation)
mapFinishedButton.grid(column = 1,row = 2)

mapSetup.mainloop()
#-----------
bugSetup = tk.Tk()
bugSetup.grid_columnconfigure((0,1,2), weight=1, uniform="column")

BugYin = tk.IntVar()
BugXin = tk.IntVar()
BugHungerin = tk.IntVar()
BCy, BCx, BCcount, BChunger = ([] for i in range(4))

BugLabelY = tk.Label(bugSetup, text = "Y position:")
BugLabelY.grid(column = 0,row = 2)
BugInputY = tk.Entry(bugSetup, textvariable = BugYin)
BugInputY.grid(column = 1,row = 2)

BugLabelX = tk.Label(bugSetup, text = "X position:")
BugLabelX.grid(column = 0,row = 3)
BugInputX = tk.Entry(bugSetup, textvariable = BugXin)
BugInputX.grid(column = 1,row = 3)

BugLabelHunger = tk.Label(bugSetup, text = "Hunger:")
BugLabelHunger.grid(column = 0,row = 4)
BugInputHunger = tk.Entry(bugSetup, textvariable = BugHungerin)
BugInputHunger.grid(column = 1,row = 4)

BugCreateButton = ttk.Button(text="Create Bug", command = BugCreationArray)
BugCreateButton.grid(column = 0,row = 5)
FinishedButton = ttk.Button(text="Finished", command = finishBugCreation)
FinishedButton.grid(column = 1,row = 5)

BugCountLabel = tk.Label(bugSetup, text = f"Number of bugs")
BugCountLabel.grid(column = 0,row = 6)
BugCountLabelno = tk.Label(bugSetup, text = bugCount)
BugCountLabelno.grid(column = 1,row = 6)


bugSetup.mainloop()
#---
TreeSetup = tk.Tk()
TreeSetup.grid_columnconfigure((0,1,2), weight=1, uniform="column")

TreeYin = tk.IntVar()
TreeXin = tk.IntVar()
TCy, TCx, TCcount,  = ([] for i in range(3))

TreeLabelY = tk.Label(TreeSetup, text = "Y position:")
TreeLabelY.grid(column = 0,row = 2)
TreeInputY = tk.Entry(TreeSetup, textvariable = TreeYin)
TreeInputY.grid(column = 1,row = 2)

TreeLabelX = tk.Label(TreeSetup, text = "X position:")
TreeLabelX.grid(column = 0,row = 3)
TreeInputX = tk.Entry(TreeSetup, textvariable = TreeXin)
TreeInputX.grid(column = 1,row = 3)

TreeCreateButton = ttk.Button(text="Create Tree", command = TreeCreationArray)
TreeCreateButton.grid(column = 0,row = 5)
FinishedButton = ttk.Button(text="Finished", command = finishTreeCreation)
FinishedButton.grid(column = 1,row = 5)

TreeCountLabel = tk.Label(TreeSetup, text = f"Number of trees:")
TreeCountLabel.grid(column = 0,row = 6)
TreeCountLabelno = tk.Label(TreeSetup, text = TreeCount)
TreeCountLabelno.grid(column = 1,row = 6)


TreeSetup.mainloop()
#---
RunSim = False
screenElements = []

#tkinter stufs
Root = tk.Tk()
Root.grid_columnconfigure((0,1,2), weight=1, uniform="column")
frame = tk.Frame(Root)
frame.grid_columnconfigure((0,1,2), weight=1, uniform="column")
command = commands(frame)
QuitButton = ttk.Button(text="Quit", command = Root.destroy)
QuitButton.grid(column=len(Map)+1, row=1)
StepButton = ttk.Button(text="Step", command = command.mainLoopCode)
StepButton.grid(column=len(Map)+1, row=2)
PrintButton = ttk.Button(text="Print Map", command = lambda: printMap(Map))
PrintButton.grid(column=len(Map)+1, row=3)
command.print_map_to_screen(Map, frame)

#-----------------
#mainloop
# ||||
# VVVV
Root.mainloop()
