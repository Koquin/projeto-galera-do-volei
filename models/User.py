class User:
    __slots__ = ['id', 'username', 'email', 'password', 'age', 'gender', 'mainRole', 'secondaryRole', 'createdAt', 'updatedAt']
    def __init__(self, id: int, username: str, email: str, password: str, age: int, gender: int, mainRole: int, secondaryRole: int, createdAt: str, updatedAt: str):
        self.id = id
        self.username = username
        self.email = email
        self.password = password
        self.age = age
        self.gender = gender
        self.mainRole = mainRole
        self.secondaryRole = secondaryRole
        self.createdAt = createdAt
        self.updatedAt = updatedAt