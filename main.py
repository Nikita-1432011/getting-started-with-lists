count = 0
l = [1,2,3,4,5]
for i in l:
    count += i

avg = count /len(l)
print(" the sum of the list is:", count)
print(" the average of the list is:", avg)

l.sort()
print("smallest element is:",l[0])
print("largest element is:",l[-1])

