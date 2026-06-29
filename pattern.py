#Right Triangle Star Pattern
'''for i in range(5):
    for j in range(i+1):
        print("*",end="")
    print()
        
#Inverted Right Triangle
for i in range(5,0,-1):
    for j in range(i+1):
        print("*",end="")
    print()
        

#Left Triangle Pattern
print("Left Triangle Pattern")
for i in range(5): #Rows
    for k in range(5-i):
        print("",end=" ")
    for j in range(i): #columns
        print("*",end="")
    print(end="\n")'''


'''#Pyramid Pattern
print("Pyramid Pattern")
n=int(input("Enter the number of rows:"))
for i in range(1,n+1):
    print(" "*(n-i)+"* " * i)


#Inverted Pattern
print("Inverted Pattern")
n=int(input("Enter the number of rows:"))
for i in range(n,0,-1):
    print(" "*(n-i)+"* " * i)

#Diamond Pattern
print("Diamond Pattern")
n=int(input("Enter the number of rows:"))
for i in range(1,n+1):
    print(" "*(n-i)+"* " * i)
for i in range(n,0,-1):
    print(" "*(n-i)+"* " * i)

#Number Pattern
print("Number Pattern")
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end="")
    print()'''

for i in range(5,0,-1):
    for j in range(i):
        print(i,end="")
    print()

'''for i in range(1,6):
    for j in range(1,i+1):
        print(j,end="")
    print()       


for i in range(5,0,-1):
    for j in range(1,i+1):
        print(j,end="")
    print()'''

'''for i in range(1,6):
    for j in range(i,0,-1):
        print(j,end="")
    print()

for i in range(5,0,-1):
    for j in range(i,0,-1):
        print(j,end="")
    print()'''

'''for i in range(1,6):
    for j in range(1,i+1):
        print(j,end="")
    for k in range(j-1,0,-1):
        print(k,end="") 
    print()


col=1
n=1
for i in range(1,5):
    for j in range(1,col+1):
        print(n,end="")
        n=n+1
    col=col+2
    print()'''


for i in range(5):
    for j in range(5):
        print("*",end="")
    print()

'''#left Triangle
print("left Triangle")
for i in range(1,6):
    for j in range(5,i,-1):
        print(" ",end="")
    for k in range(1,i+1):
        print("*",end="")
    print()
                        
# Inverted left Triangle
print("Inverted left Triangle")
for i in range(5,0,-1):
    for j in range(5,i,-1):
        print(" ",end="")
    for k in range(1,i+1):
        print("*",end="")
    print()

#Numbers patterns
print("Numbers patterns")
for i in range(1,6):
    for j in range(5,i,-1):
        print(" ",end="")
    for k in range(1,i+1):
        print(k,end="")
    print()'''


'''#Pyramid pattern 
#print("Pyramid pattern")       
for i in range(5):
    for j in range(5,i,-1):
        print(" ",end="")
    for k in range(i+1):
        print("*",end=" ")
    print()


#Inverted patteren
print("#Inverted patteren") 
for i in range(5):
    for j in range(i):
        print(" ",end="")
    for k in range(5-i):
        print("*",end=" ")
    print()

#Rectangle pattern
print("Rectangle pattern")
for i in range(5):
    for j in range(5):
        print("*",end="  ")
    print()

#square pattern
print("square pattern")
for i in range(5):
    for j in range(5):
        if i==0 or i==5-1 or j==0 or j==5-1: 
           print("*",end="")
        else:
            print(" ",end="")  
    print()''' 

