import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

final_letters = ""
final_symbols = ""
final_numbers = ""

# choose letters randomly
for number_of_letters in range(0, nr_letters):
    final_letters += random.choice(letters)

# choose symbols randomly
for number_of_symbols in range(0, nr_symbols):
    final_symbols += random.choice(symbols)

# choose numbers randomly
for number_of_numbers in range(0, nr_numbers):
    final_numbers += random.choice(numbers)

combined_list = list(final_letters + final_symbols + final_numbers)
random.shuffle(combined_list)
password = ''.join(combined_list)

print(f"Your generated password is: {password}")