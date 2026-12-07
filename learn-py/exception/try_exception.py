chai_new = {"masla": 400, "genger":400}


try:
  chai_new["hello"]

except KeyError:
  print("this key Error not exist")
  
  
  
print("Hello try catch....")