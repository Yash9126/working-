def sum_numbers(a, b):
    total = a + b
    print("The sum of", a, "and", b, "is:", total)
    return total


def calculate_average(a, b, c):
    total = a + b + c
    average = total / 3
    print(average)
    return average


def print_len(states):
    print(len(states))


def print_list(states):
    for item in states:
        print(item, end=" ")


def converter(usd_val):
    int_val = usd_val * 82.74
    print(usd_val, "USD is equal to", int_val, "INR")


def show(n):
    if n == -1:
        return
    print(n)
    show(n - 1)


sum_numbers(5, 10)
sum_numbers(20, 30)
sum_numbers(20, 56)
calculate_average(10, 20, 30)

states = ["mp", "up", "cg", "pb"]
print_len(states)
print_list(states)
print()
converter(896)