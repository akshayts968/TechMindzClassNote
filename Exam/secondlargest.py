numbers = [10,25,8,45,30,45,12]

largest1 = numbers[0]
largest2 = - 1
for i in range(1,len(numbers)):
    if numbers[i] > largest1:
        largest2 = largest1
        largest1 = numbers[i]
    elif numbers[i]!= largest1 and numbers[i] > largest2:
        largest2 = numbers[i]


print(f"Second Largest Number: {largest2}")