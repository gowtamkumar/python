class ChaiCup:
  size = 150 # cup size
  
  
  def description(self):
    return f"A {self.size}ml Chai cup"
  
cup = ChaiCup()

print(cup.description())
print(ChaiCup.description(cup))

cup_two = ChaiCup()

cup_two.size = 100

print(ChaiCup.description(cup_two))