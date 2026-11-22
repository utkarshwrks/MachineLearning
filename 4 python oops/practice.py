class Product:
    count=0
    def __init__(self,name,price):
        self.name=name
        self.price=price
        Product.count+=1

    def get_info(self):
        print(f"product is {self.name} and price is {self.price}")
    @classmethod
    def get_count(cls):
        print(f"the total obeject are {cls.count}")
    @staticmethod
    def calc_discount(price, discount):
        final_price = price - (discount * price / 100)
        print(f"discounted price = {final_price}")

p1=Product("laptop",40_000)
p2=Product("phone",10_000)
p3=Product("activa",80_000)


p1.get_info()
p2.get_info()
p3.get_info()

p1.calc_discount(p1.price,10)

Product.get_count()