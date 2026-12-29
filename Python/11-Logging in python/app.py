import logging

## logging setting


logging.basicConfig(
  level=logging.DEBUG,
  format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
  datefmt='%Y-%m-%d %H:%M:%S',
  handlers=[
    logging.FileHandler("app1.log"),
    logging.StreamHandler()
  ]
)

logger = logging.getLogger("ArithmeticApp")

def add(a,b):
  result = a+b
  logging.debug(f"Adding {a}+{b} = {result}")
  return result

def subtract(a,b):
  result = a-b
  logging.debug(f"subtracting {a}-{b} = {result}")
  return result

def multiply(a,b):
  result = a*b
  logging.debug(f"Multiply {a}*{b} = {result}")
  return result

def divide(a,b):
  try:
      result = a/b
      logging.debug(f"Division {a}/{b} = {result}")
      return result
  except ZeroDivisionError:
    logger.error("Division by zero error")
    return None
  
add(10,15)
subtract(15,10)
multiply(10,15)
divide(20,10) 