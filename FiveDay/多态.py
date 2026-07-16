# 父类，统一规范 speak 方法
class Animal:
    def speak(self):
        pass

# 子类1
class Dog(Animal):
    def speak(self):
        print("汪汪汪")

# 子类2
class Cat(Animal):
    def speak(self):
        print("喵喵喵")

# 统一入口函数，接收所有Animal子类，体现多态
def make_sound(animal):
    animal.speak()

if __name__ == "__main__":
    dog = Dog()
    cat = Cat()
    # 同一个函数，传入不同对象，执行不同逻辑 → 多态
    make_sound(dog)
    make_sound(cat)

class Computer:
    def call(self):
        print("电脑视频通话")

def dial(device):
    device.call()

dial(Computer())