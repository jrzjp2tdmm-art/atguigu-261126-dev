"""
    汽车模块 编写三个类 一个父类Vehicle 和 两个子类  Car  Bus
"""

class Vehicle:
    def __init__(self,brand,vehicle_id,day_rent):
        self.brand = brand
        self.vehicle_id = vehicle_id
        self.day_rent = day_rent


    def get_price(self,days):
        return self.day_rent * days # 父类中未做折扣计算


class Car(Vehicle):
    def __init__(self,brand,vehicle_id,day_rent,model):
        super().__init__(brand,vehicle_id, day_rent)
        self.model = model

    def get_price(self,days):
        price = super().get_price(days)
        if days > 150 :
            price *= 0.7
        elif days > 7:
            price *= 0.9
        return price

class Bus(Vehicle):
    def __init__(self,brand,vehicle_id,day_rent,seat):
        super().__init__(brand, vehicle_id, day_rent)
        self.seat = seat

    def get_price(self,days):
        price = super().get_price(days)
        if days >= 150:
            price *= 0.6
        elif days >= 7:
            price *= 0.8
        elif days >= 3:
            price *= 0.9
        return price