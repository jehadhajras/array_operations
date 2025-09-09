my_array = [ 2, 4, 8, 3, 4, 23, 1, 12, 6]
# Finding the average numbers 

average = int(sum(my_array) /len(my_array)) # i've just used the int to make the answear in integar 
print(f"The average is : {average}")

# Finding the greatest number    max_value = max(my_array)

max_value = my_array[0]
for num in my_array:
    if num > max_value :
        max_value = num 

print(f"The greatest number is : {max_value}")
        
# Finding the lowest number    min_value = min(my_array)
min_value = my_array[0]
for num in  my_array :  
    if num < min_value :
        min_value = num 

print(f"The lowest number is : {min_value}")


# Finding the sorted array ==> From least to most 

sorted_array = sorted(my_array)
print(f"The sorted array is : {sorted_array}")

# Finding the sorted array ==> From the most to least 

reversed_array = sorted( my_array,reverse=True)
print(f"The reversed array is : {reversed_array}")

# Bubble sort algorithm 
""""
numbers = [10, 5, 20, 7, 15]
n = len(numbers)

for i in range(n):
    for j in range(0, n-i-1):
        if numbers[j] > numbers[j+1]:    #    ==== >  Docstring 
            # Switch items 
            numbers[j], numbers[j+1] = numbers[j+1], numbers[j]

print(" after arrangement ", numbers)

"""
# Find the most frequently occurring value 

numbers = [10, 5, 20, 5, 15, 10, 5, 7, 20, 20]

# Create a dictionary to find the number of occurrences 
count_dict = {}

for num in numbers:
    if num in count_dict:
        count_dict[num] += 1
    else:
        count_dict[num] = 1

max_value = max(count_dict, key=count_dict.get)
print(f"Most frequently used value : {max_value}" )
print(f"Number of repetitions :" , count_dict[max_value])

"""
# The direct method 
from collections import Counter

numbers = [10, 5, 20, 5, 15, 10, 5, 7, 20, 20]
counter = Counter(numbers)

# Find the most frequently occurring value 

most_common = counter.most_common(1)
print(" Most frequently used value :", most_common[0][0])
print(" Number of repetitions : ", most_common[0][1])

"""

