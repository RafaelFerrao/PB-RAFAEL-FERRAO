def divide_lista(list, divs):
    result = []
    if len(list) % divs == 0:
        n = len(list) // divs

    for i in range(divs):
        new_list = list[i * n : i * n + n]
        result.append(new_list)
    return result


result = divide_lista([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], 3)

print(" ".join(str(lst) for lst in result))
