#for loop with else
# #ex1 # in this first print all value of for loop then print else statement
for x in range (5):
    print("iteration no {} in for loop".format(x+1))
else:
    print("else block in loop")
print("out of loop")

#ex2 # here in for loop i dont put any value so direct print else statement
for i in []:
    print(i)
else:
    print("sorry no i")

#ex3 #here in if i want 0-4 so print 0-4 then get brear or end so ddnt print else statement
for i in range(6):
    print(i)
    if i == 4:
         break
else:
    print("sorry no i")

#while loop with else
i=0
while i<7:
    print(i)
    i=i+1
else:
    print("sorry no i")