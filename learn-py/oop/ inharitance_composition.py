class BaseChai:
  def __init__(self, type_):
      self.type = type_
      
  def prepare(self):
    print(f"Preparing {self.type} Chai....")
    
  
  
class MasalaChai(BaseChai):
  def add_spices(self):
    print("adding cardmon,ginger,cloves")