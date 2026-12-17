#Ordered, immutable, allows duplicate elements
mytuple = ("apple", "banana", "cherry",28)
print(mytuple)
#if u want to create a tuple with one element, you have to add a comma after the element, otherwise it will not be recognized as a tuple.
mytuple2 = ("apple",)  # Note the comma after "apple"   
print(mytuple2)

mytuple3 = tuple(["apple", "banana", "cherry"]) #we can convert a list into a tuple using the tuple() constructor.
print(mytuple3)

item = mytuple[1]
print(item)

for i in mytuple:
    print(i)

if "banana" in mytuple:
    print("Yes, 'banana' is in the fruits tuple")
else:
    print("No, 'banana' is not in the fruits tuple")

print(len(mytuple))

tuple1 = ("a", "p","p", "l", "e")
print(tuple1.count("p")) #count() method returns the number of times a specified value occurs in a tuple.

print(tuple1.index("l")) #index() method returns the index of the first occurrence of the specified value.

my_list = list(mytuple) #we can convert a tuple into a list using the list() constructor.
print(my_list)

b = tuple1[1:4] #slicing a tuple
print(b)

c = b[::-1] #reversing a tuple
print(c)

#tuple unpacking
a = ("yash", "kumar", 28)
name, surname, age = a
print(name)
print(surname)
print(age)

tuple2 = (1,2,3,4,5)
i1, i2, *i3 = tuple2 #using * operator to unpack the remaining values into a list
print(i1)
print(i2)
print(i3)

import sys
mytuple4 = ("apple", "banana", "cherry")
mylist = ["apple", "banana", "cherry"]
print(sys.getsizeof(mytuple4), "bytes") #tuples are more memory efficient   
print(sys.getsizeof(mylist), "bytes") #lists are less memory efficient

import timeit
print(timeit.timeit(stmt="mytuple4 = ('apple', 'banana', 'cherry')", number=1000000)) #tuples are faster than lists
print(timeit.timeit(stmt="mylist = ['apple', 'banana', 'cherry ']", number=1000000)) #lists are slower than tuples      
