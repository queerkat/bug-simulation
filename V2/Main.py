import Utilities as util
global Map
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

  def indexMap(self):
    Map[self.posx][self.posy].append(self)

Map = util.create3DArray(10, 10, 1, "")
x = bug(1,1,1,1,1,1,1,1,1,1)
x.indexMap()
util.printTable(Map)
  
