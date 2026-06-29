'''#lower()
pythonlife="BHANU PRAKASH"
print(pythonlife.lower())'''

'''#upper()
pythonlife="bhanu prakash"
print(pythonlife.upper())

#endswith()
pythonlife="python language"
print(pythonlife.endswith("language"))'''

'''#startswith()
pythonlife="python language"
print(pythonlife.startswith("p"))'''

'''#replace()
pythonlife="python language"
print(pythonlife.replace("language","programming"))

#index() and find()
pythonlife="python language"
print(pythonlife.index("python"))
print(pythonlife.find("kiran"))'''

'''#count()
pythonlife="python language"
print(pythonlife.count("g"))'''

#removeprefix
pythonlife="python language"
print(pythonlife.removeprefix("python"))

#removesuffix
pythonlife="python language"
print(pythonlife.removesuffix("language"))

'''#split
pythonlife="python language"
print(pythonlife.split())'''

'''#strip
pythonlife="   python language    "
print(pythonlife)
print(len(pythonlife))
print(pythonlife.strip())
v=pythonlife.strip()
print(len(v))

#Lstrip
v=pythonlife.lstrip()
print(len(v))

#Rstrip
v=pythonlife.rstrip()
print(len(v))'''


'''#string slicing
name="PYTHON"
print(name[0:3])

#slice from Beginning
name="PYTHON"
print(name[:4])

#slice to the End
name="PYTHON"
print(name[2:])

#copy the whole string
name="PYTHON"
print(name[:])


#Negative indexing
name="PYTHON"
print(name[-3:])

#skip characters
name="PYTHON"
print(name[0:6:2])


#Reverse a string
name="PYTHON"
print(name[::-1])'''


'''#string concatenation
a="Bhanu"
b="Prakash"
print(a+b)

#Format string
name="Bhanu"
print(f"welcome {name}")'''


#Escape character
print("Bhanu \' prakash")
print("Bhanu \\ prakash")
print("Bhanu \n prakash")
print("Bhanu \r prakash")
print("Bhanu \t prakash")
print("Bhanu \b prakash")
print("Bhanu \f prakash")
print("Bhanu \000 prakash")