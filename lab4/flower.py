class Flower:
    def __init__(self, flowername: str, petal_count: int, price: float):
        self.flowername = flowername
        self.petal_count = petal_count
        self.price = price

    # setter methods
    def set_name(self, name: str):
        self.flowername = name

    def set_petals(self, petals: int):
        self.petal_count = petals

    def set_price(self, price: float):
        self.price = price

    # getter methods
    def get_name(self):
        return self.flowername

    def get_petals(self):
        return self.petal_count

    def get_price(self):
        return self.price

    def get_price(self):
        return self.price

flower1 = Flower("Rose", 20, 5.99)
flower2 = Flower("Lilac", 10, 4.99)
flower12 = Flower("Tulip", 15, 3.49)

print(flower1.get_name())      
print(flower1.get_petals())    
print(flower1.get_price())     
   
print(flower12.get_name())      
print(flower12.get_petals())    
print(flower12.get_price()) 
