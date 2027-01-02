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
s2 = student("priyanshu", 18)
print(s2.name)
print(s2.age)
s3 = student("riddhi", 6)
print(s3.name)
print(s3.age)   