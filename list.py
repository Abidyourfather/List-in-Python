#Empty List
empty_List = []
empty_List2 = list()
print(f"{empty_List}, {empty_List2}")
#List with elements
numbers = [1,2,3,4,5]
mixed_List = [1, "Hello", 3.14, True, [1,2,3]]
print(mixed_List)

#Accessing any elements from a list 
fruits = ["apple", "banana", "cherry", "orange", "watermelon"]

print(fruits[0])  #Positive Indexing
print(fruits[-1]) #Negetive Indexing
print(f"Length/Size of the list = {len(fruits)}")

print(f"The last elements of a list using the formula = {fruits[len(fruits)-1]}")
print(f"Index value f cherry = {fruits.index("cherry")}")

#slicing a list
numbers = [0,1,2,3,4,5,6,7,8,9,10,11,12] 

print(numbers[3:7])
print(numbers[:5])
print(numbers[3:])
print(numbers[::8])

#reversing a list 
print(numbers[::-1])

fruits = ["apple", "banana", "cherry", "orange"]
#modifying a list 
fruits[len(fruits)-1] = "Dates"
print(fruits)

#adding elements in a list
fruits.append("Mango")#adding element as the last one of the list
print(fruits)
fruits.insert(2,"cherry")
print(fruits)

# removing elements from a list
fruits.pop(1)
print(fruits)
fruits.remove("Mango")
print(fruits)
fruits.clear()
print(fruits)

