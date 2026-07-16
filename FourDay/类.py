# class Student:
#     def __init__(self, name, age, height, sex, score):
#         self.name = name
#         self.age = age
#         self.height = height
#         self.sex = sex
#         self.score = score
#     def run(self):
#         print(self.name, "正在运动")
#     def getage(self):
#         print(self.age)
# 
# 
# stu1 = Student("张三", 18, 175, "男", 90)
# stu1.getage()
# stu1.run()
# print(stu1.height)
# print(stu1)
# print(stu1.__dict__)
# 
class Car:
    def __init__(self, name, color, price):
        self.name = name
        self.color = color
        self.price = price
    def __str__(self):
       return "车名：%s, 颜色：%s, 价格：%s" % (self.name, self.color, self.price)
    def __repr__(self):
        return f"Car({self.name}, {self.color}, {self.price})"
    def __call__(self, *args, **kwargs):
        print("正在使用call方法")
        self.price += 10000
        return self.price
    def __eq__(self, other):
        if not isinstance(other, Car):
            return False
        return self.price == other.price and self.name == other.name
    def __gt__(self, other):
        if not isinstance(other, Car):
            return False
        return self.price > other.price
    def __lt__(self, other):
        if not isinstance(other, Car):
            return False
        return self.price < other.price
    def __len__(self):
        return self.price

if __name__ == "__main__":
    car1 = Car("保时捷", "黑色", 1000000)
    car2 = Car("保时捷", "白色", 1000000)
    print(car1)
    print(repr(car1))
    print(car2)
    print(car1())
    print(car1 == car2)
    print(car1 > car2)
    print(car1 < car2)
    print(len(car1))