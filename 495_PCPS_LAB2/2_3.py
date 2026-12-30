# calculate simple interest
from time import time


def simple_interest(principal, rate, time):
  return (principal * rate * time) / 100
p = int(input("Enter the principal amount: "))
r = int(input("Enter the rate of interest: "))
t = int(input("Enter the time period: "))
print("The simple interest is:", simple_interest(p, r, t))