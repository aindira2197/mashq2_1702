#1
numbers = [1, 2, 2, 3, 1, 4, 2, 3]

count_dict = {}

for num in numbers:
    if num in count_dict:
        count_dict[num] += 1
    else:
        count_dict[num] = 1

print(count_dict)
#2
numbers = [1, 2, 2, 3, 1, 4, 2, 3]

count_dict = {}

for num in numbers:
    count_dict[num] = count_dict.get(num, 0) + 1

print(count_dict)
