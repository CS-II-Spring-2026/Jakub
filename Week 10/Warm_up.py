
# def multiply(x, y):
#     return x * y
# x = int(input("Enter the first number: "))
# y = int(input("Enter the second number: "))
# result = multiply(x, y)
# print(result)

# numbers = [3,4,5,6,9]
# found_index = -1
# target = int(input("Enter the number to search for: "))

# for i in range(len(numbers)):
#     if numbers[i] == target:
#         found_index = i
#         break

# if found_index != -1:
#     print(f"Found at index: {found_index}")
# else:   
#     print("Not found")


numbers = [2,5,8,12,16,23,38,56,72,91]
target = int(input("Enter a number: "))
low = 0
high = len(numbers) - 1
found_index = -1
steps = 0
while low <= high:
    steps += 1
    mid = (low + high) // 2
    if numbers[mid] == target:
        found_index = mid
        break
    elif numbers[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
if found_index != -1:
    print(f"Found at index: {found_index}, with {steps} steps")
else:
    print("Not found")