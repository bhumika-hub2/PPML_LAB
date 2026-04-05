#write a program to create a list which contains some group of fruits name,
#Display the elements of the list from the last index to 1st index and also
#show the length of each element of the list.
#create another list which contains the reverse of each elements.
fruits = ['apple', 'banana', 'cherry', 'date', 'elderberry']
# Display elements from last index to first index
print("Fruits in reverse order:")
for i in range(len(fruits)-1, -1, -1):
    print(fruits[i])

# Show the length of each element
print("\nLength of each fruit name:")
for fruit in fruits:
    print(f"{fruit}: {len(fruit)}") 
# Create another list with the reverse of each element
reversed_fruits = [fruit[::-1] for fruit in fruits]
print("\nReversed fruit names:")
for reversed_fruit in reversed_fruits:
    print(reversed_fruit)
