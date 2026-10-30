# words = ["I", "like", "Python"]
# print(words)

# word = "Python"
# chars = list(word)
# print(chars)
# print(chars[0])

# words[0] = "abc"
# print(words[0])

# string = "Python"
# string[0] = "T"
# print(string)

# append() 方法

list1 = [0, 1, 2, 3]
print(list1)

list1.append(4)
print(list1)

list1.append([5, 6, 7, 8, 9])
print(list1)

for i in range(4, 10):
    list1.append(i)
print(list1)

# extend() 方法

list2 = []
word = 'Python'
list2.extend(word)
print(list2)

# insert() 方法

list3 = ['I', 'Python']

list3.insert(1, 'love')
print(list3)

# del 语句

del list3[1]
del list3

# remove() 方法

list2.remove('P')
print(list2)

# 列表推导式

list10 = [1, 2, 3, "Hello"]
list11 = []

# 循环
for i in list10:
    list11.append(i)

# 推导式
list11 = [i for i in list10]