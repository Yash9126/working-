# class student:
#     name="yash"

# s1 = student()
# print(s1)
class student:
    def __init__(self, fullname, age):
        self.name = fullname
        self.age = age


s1 = student("yash", 20)
print(s1.name)
print(s1.age)