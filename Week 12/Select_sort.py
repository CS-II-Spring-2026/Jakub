import numpy as np 
np.random.seed(42)
numbers  = np.random.randint(1,1000,100).tolist()
n = len(numbers) - 1


for i in range(n):
    min_index = i
    
    for j in range(i+1, n):
        if numbers[j] < numbers[min_index]:
            min_index = j
            #swap function
            temp = numbers[i]
            numbers[i] = numbers[min_index]
            numbers[min_index] = temp

print(numbers)