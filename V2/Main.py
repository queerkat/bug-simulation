import Utilities as util
global Map, bugList
class bug():
  def __init__(self, posx, posy, health, maxHealth, hunger, efficiency, baseToProcreate, speed, weight, mutability):
    self.posx, self.posy = posx, posy
    self.position = [posx, posy]
    self.health, self.maxHealth = health, maxHealth
    self.hunger = hunger
    self.efficiency = efficiency
    self.ProcreateBase = baseToProcreate
    self.maxSpeed = speed
    self.weight = weight
    self.mutability = mutability

  def indexMap(self, ogposx = -1, ogposy = -1):
    if Map[self.posx][self.posy] == 0:
      Map[self.posx][self.posy] = self
    else:
      if ogposy == -1 or ogposy == -1:
        self.health = 0
      else:
        self.posx, self.posy = ogposx, ogposy
        self.position = [ogposx, ogposy]
  def death(self):
    bugList.remove(self)
    Map[self.posx][self.posy] = 0
  def mainLoop(self):

    if self.health == 0:
      self.death()
bugList = []
Map = util.create2DArray(10, 10, 0)
bugList.append(bug(1,1,1,1,1,1,1,1,1,1))
bugList[0].indexMap()
util.printTable(Map)
bugList[0].death()
util.printTable(Map)
  
