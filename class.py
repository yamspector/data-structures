class animal:

  def __init__(self,color,animal_type, skin_texture, habitat, diet, preferance):
    self.color = color
    self.animal_type = animal_type
    self.skin_texture = skin_texture
    self.habitat= habitat
    self.diet = diet
    self.preferance=preferance
  def get_habitat(self):
    return self.habitat
  
  def set_habitat(self,new_habitat):
    self.habitat = new_habitat

  def increase_preferance(self):
    self.preferance= self.preferance + 1

  def showAnimal(self):
    print("Hello i am a animal with {}, {}, {}, {}".format(self.color, self.animal_type, self.skin_texture, self.habitat, self.diet, self.preferance))

lion = animal("yellow", "mammal", "furry", "hot climate", "meat",1)
lion.showAnimal()
lion.increase_preferance()
lion.showAnimal()
print(lion.get_habitat())
lion.set_habitat("safari")
lion.showAnimal