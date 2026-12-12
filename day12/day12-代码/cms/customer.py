"""
    customer模块 用于编写Customer类 客户类
"""
import re


class Customer:
    def __init__(self, c_id, name, age = "None", phone = "None", email = "None"):
        self.id = c_id
        self.name = name
        self.age = age
        self.phone = phone
        self.email = email

    @staticmethod
    def check_cid(c_id:str):
        return c_id.isdecimal()

    @staticmethod
    def check_name(name:str):
        return name.isalpha()

    @staticmethod
    def check_age(age:str):
        return age.isdecimal()

    @staticmethod
    def check_email(email:str):
        regex = r"^[\w!#$%&'*+-/=?^`{|}~.]+@[\w!#$%&'*+-/=?^`{|}~.]+\.[a-zA-Z]{2,}$"
        # return True if re.match(regex, email) else False
        return bool(re.match(regex, email))

    @staticmethod
    def check_phone(phone:str):
        regex = r"^1[3-9]\d{9}$"
        return bool(re.match(regex, phone))


    def __str__(self):
        return f"id : {self.id:<10} name : {self.name:<10} age : {self.age:<10}  phone : {self.phone:<15}  email : {self.email:<20}"


if __name__ == '__main__':
    c1 = Customer(101,"赵四" , "None", "None", "None")
    print(c1)




