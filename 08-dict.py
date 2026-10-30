# 直接创建

# 空字典
d = {}

# 带初始值
d = {"name": "张三", "age": 18, "fav-lan": "Python"}

# 使用 dict() 构造函数

# 空字典
d = dict()

# 通过关键字参数(键必须是合法标识符)
d = dict(name="张三", age=18)

# 通过键值对序列(列表/元组)
d = dict([("name", "张三"), ("age", 18)])

# 通过另一个字典(浅拷贝)
d1 = {"a": 1, "b": 2}
d2 = dict(d1)

# 取值
print(d["name"])