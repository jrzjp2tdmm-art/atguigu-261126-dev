"""
    主界面模块
"""

import service


print("**********************欢迎光临尚硅谷汽车租赁公司**********************")

print("1.轿车    2.客车")

choice = int(input("请选择要租赁的汽车类型\n"))

brand = None
model = None
seat = None
if choice == 1:
    # 轿车
    brand = "宝马" if input("请选择要租赁的汽车品牌：1.宝马   2.奔驰\n") == "1" else "奔驰"
    if brand == "宝马":
        model = "330Li" if input("请选择汽车型号 1. 330Li   2. 740Li\n") == "1" else "740Li"
    else:
        model = "E300" if input("请选择汽车型号 1. E300   2. S450\n") == "1" else "S450"
else:
    # 客车
    brand = "金杯" if input("请选择要租赁的汽车品牌：1.金杯   2.金龙\n") == "1" else "金龙"
    seat = 16 if input("请选择要租赁的汽车座位数 1. 16座  2. 34座\n") == "1" else 34


print(brand, model, seat)

vehicle = service.get_vehicle(brand,model,seat)

print(vehicle)

days = int(input("请输入要租赁的天数\n"))

price = vehicle.get_price(days) #多态

print("分配给你的车牌是：" , vehicle.vehicle_id)
print("你应支付的租金：" , price)




