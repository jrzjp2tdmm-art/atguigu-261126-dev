"""
    业务逻辑层
        1.初始化车辆信息
        2.根据用户选择的信息查找车辆
"""
from vehicle import Car,Bus

vehicle_list = [
    Car("宝马" , "粤A88888" , 500 , "330Li"),
    Car("宝马" , "粤A77777" , 1200 , "740Li"),
    Car("奔驰" , "粤A55555" , 600 , "E300"),
    Car("奔驰" , "粤A66666" , 1500 , "S450"),
    Bus("金杯" , "粤B12345" , 666 , 16),
    Bus("金杯" , "粤B56231" , 999 , 34),
    Bus("金龙" , "粤B88995" , 666 , 16),
    Bus("金龙" , "粤B77445" , 999 , 34)
]


def get_vehicle(brand,model,seat):
    vehicle = None
    for v in vehicle_list:
        if isinstance(v, Car):
            if v.brand == brand and v.model == model:
                vehicle = v
                break
        elif isinstance(v,Bus):
            if v.brand == brand and v.seat == seat:
                vehicle = v
                break
    return vehicle