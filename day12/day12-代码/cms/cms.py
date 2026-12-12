"""
    客户管理系统 界面操作模块

    shift + tab 往左边缩进
    tab 右边缩进
"""

from customer import Customer

class CMS:
    def __init__(self):
        # key 客户id
        # value 客户对象
        self.customers_dict = {}

    def add_cus_id(self):
        c_id = "None"
        for i in range(3):
            if i < 2:
                c_id = input("请输入客户id\n")
                if Customer.check_cid(c_id):
                    break
                else:
                    print("id必须为纯数字格式")
            else:
                c_id = input("最后一次机会，请输入客户id\n")
                if Customer.check_cid(c_id):
                    break
                else:
                    print("终止添加客户id")
                    return False

        if c_id in self.customers_dict:
            print("客户id已存在，不能重复添加")
            return False
        return c_id

    @staticmethod
    def add_cus_name():
        name = "None"
        for i in range(3):
            if i < 2:
                name = input("请输入客户姓名\n")
                if Customer.check_name(name):
                    break
                else:
                    print("客户姓名只能包含字母和汉字")
            else:
                name = input("最后一次机会，请输入客户姓名\n")
                if Customer.check_name(name):
                    break
                else:
                    print("终止添加客户姓名")
                    return False
        return name

    @staticmethod
    def add_cus_age():
        age = input("请输入年龄\n")
        if Customer.check_age(age):
            return age
        print("暂时不添加年龄也可以")
        return "None"

    @staticmethod
    def add_cus_phone():
        phone = input("请输入客户电话\n")
        if Customer.check_phone(phone):
            return phone
        print("暂时不添加电话也可以")
        return "None"

    @staticmethod
    def add_cus_email():
        email = input("请输入邮箱\n")
        if Customer.check_email(email):
            return email
        print("暂时不添加邮箱也可以")
        return "None"

    def add_customer(self):
        if not (c_id := self.add_cus_id()):
            return

        if not (name := CMS.add_cus_name()):
            return
        age = CMS.add_cus_age()
        phone = CMS.add_cus_phone()
        email = CMS.add_cus_email()
        customer = Customer(c_id, name, age, phone, email)
        self.customers_dict[c_id] = customer
        print("添加客户成功")

    @staticmethod
    def display_menu():
        print("*******************************欢迎使用客户管理系统*******************************")
        print("1 添加客户")
        print("2 修改客户")
        print("3 删除客户")
        print("4 查询客户")
        print("5 显示所有客户")
        print("6 退出")

    def show_all_customers(self):
        if  len(self.customers_dict) == 0:
            print("暂无客户信息")
            return
        for key , item in self.customers_dict.items():
            print(f"{key} : {item}")


    def start(self):
        try:
            while True:
                CMS.display_menu()
                choice = input("请选择操作")
                match choice:
                    case "1":
                        self.add_customer()
                    case "2":
                        print("修改客户")
                    case "3":
                        print("删除客户")
                    case "4":
                        print("查询客户")
                    case "5":
                        self.show_all_customers()
                    case "6":
                        print("退出")
                        break
        except KeyboardInterrupt:
            print("退出")

if __name__ == "__main__":
    cms = CMS()
    cms.start()




