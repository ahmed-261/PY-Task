import random
number_of_digits=int(input("Enter Number of Digits: "))
print(f"Okay I will Generate Password with Length {number_of_digits}:\n")
for i in range (number_of_digits):
	print(chr(random.randint(33,127)),end='')