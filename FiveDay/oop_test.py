class Device:
    # 形参不用__，规范改为ram
    def __init__(self, ram, name, price=100):
        self.name = name
        self.price = price
        self.__ram = ram  # 实例私有内存

    def show(self):
        print(f"设备名称：{self.name}，价格：{self.price}")

    def buy(self):
        print(f"花费{self.price}，购买了{self.name}")

    # 获取私有内存
    def get_ram(self):
        return self.__ram

    # 修改内存带校验
    def set_ram(self, num):
        if isinstance(num, int) and num > 0:
            self.__ram = num
            print(f'内存已修改为：{self.__ram}G')
        else:
            print('内存必须是正整数')


class Phone(Device):
    # 入参顺序：name, price, ram, size，brand默认华为
    def __init__(self, name, price, ram, size, brand='华为'):
        # 父类顺序 ram, name, price
        super().__init__(ram, name, price)
        self.size = size
        self.brand = brand

    # 重写show
    def show(self):
        print(f"手机：{self.name}，价格：{self.price}，尺寸：{self.size}，品牌：{self.brand}")

    # 重写buy，保留父类逻辑再拓展
    def buy(self):
        super().buy()
        print(f"组装成了{self.brand}手机，尺寸为{self.size}，价格{self.price}")


class Pad(Device):
    def __init__(self, name, price, ram, size):
        super().__init__(ram, name, price)
        self.size = size

    # 重写show，删掉多余的buy调用
    def show(self):
        print(f"平板：{self.name}，价格：{self.price}，尺寸：{self.size}")

    # 重写buy方法，和手机保持统一多态规范
    def buy(self):
        super().buy()
        print(f"组装成{self.size}英寸平板，售价{self.price}")


if __name__ == '__main__':
    # 参数顺序：name, price, ram(数字), size
    phone = Phone('华为手机', 5000, 12, '6.5')
    phone.show()
    phone.buy()
    print(f"手机原始内存：{phone.get_ram()}G")
    phone.set_ram(16)
    print(f"修改后内存：{phone.get_ram()}G\n")

    pad = Pad('MatePad', 3000, 8, '11英寸')
    pad.show()
    pad.buy()
    print(f"平板内存：{pad.get_ram()}G")
    pad.set_ram(-4)  # 测试非法内存