numbers = [1,2,3,5,6,7,8]

size = len(numbers) + 1
# print(size)
sum = size*(size+1)/2
# print(sum)

for num in numbers:
    sum -= num

print(f"Missing Number is {int(sum)}")