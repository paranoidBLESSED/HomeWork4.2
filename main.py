elements = [0, 1, 7, 2, 4, 8]
if len(elements) == 0:
    print(0)
else:
    sum_index = 0
    for index in range(0, len(elements), 2):
        sum_index += elements[index]
    result = sum_index * elements[-1]
    print(result)