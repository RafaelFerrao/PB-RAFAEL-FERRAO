def sum(str_nums):
    sum = 0
    for num in str_nums.split(","):
        sum += int(num)

    return sum


str = "1,3,4,6,10,76"
print(sum(str))
