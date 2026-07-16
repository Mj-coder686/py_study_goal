class Car:
    def __init__(self, name, color,price):
        self.name = name
        self.color = color
        # 私有
        self.__price = price
    def run(self):
        print('%s %s is running...' % (self.color, self.name))
    def stop(self):
        print('%s %s is stopped.' % (self.color, self.name))
    def get_price(self):
        return self.__price

    def set_price(self, num):
        if isinstance(num, int) and num > 0:
            self.__price = num
            print('价格已修改为：%d' % self.__price)
        else:
            print('价格必须是正数')

if __name__ == '__main__':
    car = Car('保时捷', '白', 1000000)
    car.run()
    car.stop()
    print(car.get_price())
    car.set_price(800000)
    print(car.get_price())


class Account:
    def __init__(self, name, money):
        self.name = name
        self.__balance = money  # 双下划线私有

    # 获取余额
    def get_balance(self):
        return self.__balance

    # 修改余额带校验
    def set_balance(self, num):
        if isinstance(num, int) and num >= 0:
            self.__balance = num
            print("余额修改成功")
        else:
            print("金额必须是非负整数！")

    # 打印对象时自动执行，展示信息
    def __str__(self):
        # 类内部可以直接访问 __balance
        return f"账户名：{self.name}，当前余额：{self.__balance}"


if __name__ == "__main__":
    acc = Account("小明", 1000)

    # 1. print对象，会走__str__，能看到余额
    print(acc)

    # 2. 外部直接访问私有属性，报错！就算有__str__也不行
    # print(acc.__balance)  # 运行报错 AttributeError

    # 3. 只能通过get方法拿
    print(acc.get_balance())

    # 修改余额
    acc.set_balance(2000)
    print(acc)