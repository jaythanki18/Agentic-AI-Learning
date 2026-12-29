from logger import logging

def add(a,b):
  logging.debug("The addition taking place")
  return a+b

logging.debug("Calling the addition function")
add(10,2)