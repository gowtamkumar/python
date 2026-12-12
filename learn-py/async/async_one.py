import asyncio


async def brew_chai():
  print(f"Brwing chai...")
  await asyncio.sleep(2)
  print("Chai is Ready")
  
asyncio.run(brew_chai())


async def brew(name):
    print(f" Brewing {name} ....")
    await asyncio.sleep(2)
    print(f"{name} is ready...")
    
async def main():
  await asyncio.gather(
    brew("Masala chai"),
    brew("Green chai"),
    brew("Ginger Chai")
  )
  
  
  
asyncio.run(main())