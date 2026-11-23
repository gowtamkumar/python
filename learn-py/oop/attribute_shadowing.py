class Chai:
  temperature = "Hot"
  strength = "Strong"
  
cutting = Chai()
print(cutting.strength)

cutting.temperature = "Mild"
cutting.cup = "small"

print("After changing ", cutting.temperature)
print("Cup size is ", cutting.cup)
print("Direct look into the class ", Chai.temperature)

del cutting.temperature
print(cutting.temperature)
del cutting.cup
print(cutting.cup)
