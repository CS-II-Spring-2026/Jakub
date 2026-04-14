numbers = [4, 8, 15, 16, 23, 42]
target = 15
low = 0
high = len(numbers) - 1
found_index = -1
while low <= high:
    mid = (low + high) // 2
    if numbers[mid] == target:
        found_index = mid
        break
    elif numbers[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
if found_index != -1:
    print(f"Found at index: {found_index}")
else:
    print("Not found")