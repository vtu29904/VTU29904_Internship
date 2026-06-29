'''#Class & Object
class Bhanu:
    print("this is class")
    def display(self):
        a=10
        b=14
        print(a,b)
obj=Bhanu()
obj.display()
print(obj.display)



class pythonlife():
    a=4
    print(a)



class pythonlife():
    a=4
    def output(self):
        print(self.a)

b=pythonlife()
b.output()



class dog():
    name="Tommy"
dog1=dog()
print(dog1.name)  



class student():
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display(self):
        print("Name:",self.name)
        print("Marks:",self.marks)
s1=student("Ravi",95)
s1.display() '''       



'''#Inheritance
#>Single inheritance
class parent():
    def output(self):
        print("i am the parent")
class child(parent):
    def outputc(self):
        print("i am the child")        
c=child()
c.outputc()
c.output()

#>Multilevel inheritance
class Grandfather():
    def outputgf(self):
        print("i am the Grandfather")
class parent(Grandfather):
    def output(self):
        print("i am the parent")
class child(parent):
    def outputc(self):
        print("i am the child")        
c=child()
c.outputc()
c.output()
c.outputgf()

#>Multiple inheritance
class father():
    def outputgf(self):
        print("i am the grndfather")
class mother():
    def output(self):
        print("i am the parent")
class child(father,mother):
    def outputc(self):
        print("i am the child")        
c=child()
c.outputc()
c.output()
c.outputgf()

#>Hierarchical inheritance
class father():
    def outputgf(self):
        print("i am the father")
class Child1(father):
    def output(self):
        print("i am the child1")
class Child2(father):
    def outputc(self):
        print("i am the child2")        
c=Child1()
c2=Child2()
c.output()
c.outputgf()
c2.outputc()
c2.outputgf()'''



'''#Encapsulation
class demo():
    def __init__(self,a,b):
      self.__a=a #private
      self._b=b #protected
class demo2(demo):
    def output(self):      
       print(self._b)
d=demo2(3,2)
d.output()'''


class Student:
    def __init__(self):
        self.__marks = 90   # Private variable

    def show_marks(self):
        print("Marks:", self.__marks)

s = Student()
s.show_marks()



#Polymorphism
def add(a,b):
    print(a+b)
add(1,2)
add("a","b")
add([1,2],[2,3])    
add((3,4),(4,5))