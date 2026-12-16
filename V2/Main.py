import Utilities as util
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
