def SquaredValues (beg, end):
 list = []
 for i in range(beg, end):
  list. append (i**2)
list_even = []
list_odd = []

for i in list:
    if 1%2==0:
       list_even. append (1)
    else:
       list_odd. append (1)

print ("Here's a list of even squares within specified range", list_even)
print("Here's a list of odd squares within specified range", list_odd)

beg = int(input("Enter starting range : "))
end = int(input("Enter end range : "))

SquaredValues (beg, end)