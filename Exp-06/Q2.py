#write a program to create a dictionary and inpput keys and value . 
#then create another dictionary which collects the value of first dictionary as key and key of first dictionary as values
#then display the elements of the both dictionaries.

# Create the first dictionary
first_dict = {}
# Input keys and values from the user
num_entries = int(input("Enter the number of entries for the dictionary: "))
for _ in range(num_entries):
    key = input("Enter key: ")
    value = input("Enter value: ")
    first_dict[key] = value

# Create the second dictionary with keys and values swapped
second_dict = {value: key for key, value in first_dict.items()}

# Display the elements of both dictionaries
print("\nFirst Dictionary:")
for key, value in first_dict.items():
    print(f"{key}: {value}")

print("\nSecond Dictionary:")
for key, value in second_dict.items():
    print(f"{key}: {value}")

