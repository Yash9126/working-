# ef sum(a,b):
#     sum = a + b 
#     print("The sum of", a, "and", b, "is:", sum)
#     return sum
# sum(5, 10)
# sum(20, 30)
# sum(20,56)
# def calculate_average(a, b, c):
#     sum = a+b+c
#     avg = sum/3
#     print(avg)
#     return avg

# calculate_average(10, 20, 30)

#1 questions ??
# state=["mp","up","cg","pb"]

# def print_len(states):
#     print(len(states))

# print_len(state)

# 2 questions ??
# state=["mp","up","cg","pb"]

# def print_list(states):
#     for items in states:
#         print(items, end=" ")

# print_list(state)

# def converter(usd_val):
#     int_val = usd_val * 82.74
#     print(usd_val, "USD is equal to", int_val, "INR")

# converter(896)


def show(n):
    if n == -1:
        return
    print(n)
    show(n - 1)


show(5)
