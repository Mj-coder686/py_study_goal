class Phone:
    brand = "小米"

    def __init__(self,model :  str, price : int,ram : int):
        self.model = model
        self.price = price
        self.ram = ram
        print("手机创建成功")
    def __call__(self, *args, **kwargs):
        self.price -= 500
        return self.price
    def __str__(self):
        return f"手机品牌是{self.brand},手机型号是{self.model},手机价格是{self.price},手机内存是{self.ram}"
    def __del__(self):
        print("手机被删除")
    def __repr__(self):
        return f"Phone('{self.model}', {self.price}, '{self.ram}')"
    def __eq__(self, other):
        if not isinstance(other, Phone):
            return False
        return self.price == other.price and self.model == other.model
    def __gt__(self, other):
        if not isinstance(other, Phone):
            return False
        return self.price > other.price
    def __lt__(self, other):
        if not isinstance(other, Phone):
            return False
        return self.price < other.price
    def __len__(self):
        return self.ram
    def call(self):
        print(f"{self.model}正在打电话")

if __name__ == '__main__':
    phone1 = Phone("小米10", 5000, 8)
    phone2 = Phone("小米10", 5000, 8)
    phone3 = Phone("小米10", 5000, 8)
    print(phone1)
    print(phone2)
    print(phone3)
    print(phone1 == phone2)
    print(phone1 > phone2)
    print(phone1 < phone2)
    print(phone1.brand)
    phone1.brand = "华为"
    print(phone1.brand)
    print(phone1())
    print(len(phone1))