from models.User import User
class UserRepository:
    users = [
        {
            "id": 2,
            "username": "Iago2",
            "email": "iago3@gmail.com",
            "password": "hashed_iago123",
            "age": 90,
            "gender": 2,
            "mainRole": 3,
            "secondaryRole": 4,
            "createdAt": "2023-10-10T10:00:00",
            "updatedAt": "2023-10-10T10:00:00"
        }
    ]

    @staticmethod
    async def getUserByEmail(email: str):
        email = email.strip().lower()
        print("In UserRepository, method: getUserByEmail, variables:", email)
        for user in UserRepository.users:
            print("Checking user:", user)
            if user["email"].lower() == email:
                print("User found:", user)
                return user
        print("User not found for email:", email)
        return None
    
    @staticmethod
    async def getUserById(userId: int):
        print("In UserRepository, method: getUserById, variables: " + str(userId))
        for user in UserRepository.users:
            if user["id"] == userId:
                return user
        return None
    
    async def createUser(registerUserDto):
        print("In UserRepository, method: createUser, variables: ", registerUserDto)
        return User(
            3,
            registerUserDto.email,
            registerUserDto.username,
            registerUserDto.password,
            registerUserDto.age,
            registerUserDto.gender,
            registerUserDto.mainRole,
            registerUserDto.secondaryRole,
            "2023-10-10T10:00:00",
            "2023-10-10T10:00:00"
        )
    
    @staticmethod
    async def updateUser(userId: int, updatedData: dict):
        print("In UserRepository, method: updateUser, variables: ", userId, updatedData)
        for user in UserRepository.users:
            if user["id"] == userId:
                user.update(updatedData)
                user["updatedAt"] = "2025-10-15T14:00:00"
                return user
        return None
    
    @staticmethod
    async def deleteUser(userId: int):
        for index, user in enumerate(UserRepository.users):
            if user["id"] == userId:
                deletedUser = UserRepository.users.pop(index)
                return deletedUser
        return None