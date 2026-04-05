#write a program to create a string which contain a paragraph. now find 
#1. the number of words in the string.
#2. How many palindrome words are there in the string.
#3. print each word in reverse order.
paragraph = input("Enter a paragraph: ")
words = paragraph.split()
num_words = len(words)
def is_palindrome(word):
    return word == word[::-1]
palindrome_count = sum(is_palindrome(word) for word in words)
reversed_words = [word[::-1] for word in words]
print(f"Number of words: {num_words}")
print(f"Number of palindrome words: {palindrome_count}")
print("Words in reverse order:")
for word in reversed_words:
    print(word)
