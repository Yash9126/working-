# f= open("demo.txt","rb")
# data=f.read()
# print(data)
# print(type(data))
# f.close()
# import os
# os.remove("demo.txt")
with open("demo.txt","w") as f:
    f.write("Hello, World!")
with open("demo.txt","r") as f:
    data=f.read()
    print(data)
    print(type(data))