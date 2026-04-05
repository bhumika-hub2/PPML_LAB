#Write a program to input a sentense and store each word in a list and then display the list in reverse order and also show the length of each word in the list.
#now display the elements of list among with its index using (enumerate{}).
#Create another list l2 having elements as a series of number. now use zip{} to combine the elements.


sentence = input("Enter a sentence: ")

words = sentence.split()

print("\nWords with their indices:")
for index, word in enumerate(words):
    print(f"Index {index}: {word}")

l2 = [1, 2, 3, 4, 5]

print("\nCombined elements:")
for word, number in zip(words, l2):
    print(f"{word}: {number}")