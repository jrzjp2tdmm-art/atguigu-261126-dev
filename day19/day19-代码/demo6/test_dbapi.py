
class DBAPI:
    def add(self,sql)->  int:
        pass


    def remove(self,sql) -> int:
        pass


    def update(self,sql) -> int:
        sql = "select * from user where username = %s and password = %s or 1 = 1 "
        pass


    def get(self,sql) -> list[type]:
        pass

class MySQLDBAPIIMPL(DBAPI):
    def add(self, sql) -> int:
        pass

    def remove(self, sql) -> int:
        pass

    def update(self, sql) -> int:
        pass

    def get(self, sql) -> list[type]:
        pass

class Oracle(DBAPI):
    def add(self, sql) -> int:
        pass

    def remove(self, sql) -> int:
        pass

    def update(self, sql) -> int:
        pass

    def get(self, sql) -> list[type]:
        pass

class SQLServer(DBAPI):
    def add(self, sql) -> int:
        pass
    def remove(self, sql) -> int:
        pass