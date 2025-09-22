a=int(input("Enter a number: "))
odd_numbers=[]
for i in range(1,a+1):
    odd=2 * i - 1
    odd_numbers.append(odd)
odd_numbers_str=[]
for num in odd_numbers:
    odd_numbers_str.append(str(num))
output=", ".join(odd_numbers_str)
print(output)