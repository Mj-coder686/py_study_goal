class Phone:
    def __init__(self, brand):
        self.brand = brand

    def call(self):
        print(f"{self.brand}打电话")

class Iphone(Phone):
    # 修正 __init__
    def __init__(self, brand, system = "IOS"):
        super().__init__(brand)
        self.system = system

    def call(self):
        super().call()
        print(f"{self.brand}的{self.system}系统打电话")


p1 = Iphone("apple")
p1.call()
p2 = Iphone("华为", "android")
p2.call()