from services.UserService import UserService
from exceptions.BodyNotFoundException import BodyNotFoundException

class UserController:
    @staticmethod
    async def updateUser(userId: int, updateUserDto):
        print("In UserController, method: updateUser, variables: ", userId, updateUserDto)
        if not updateUserDto:
            raise BodyNotFoundException()
        updatedUser = await UserService.updateUser(userId, updateUserDto)
        return updatedUser
    
    @staticmethod
    async def deleteUser(userId: int):
        print("In UserController, method: deleteUser, variables: ", userId)
        deletedUser = await UserService.deleteUser(userId)
        return deletedUser
    
    @staticmethod
    async def getUserById(userId: int):
        print("In UserController, method: getUserById, variables: ", userId)
        user = await UserService.getUserById(userId)
        return user
    
    @staticmethod
    async def getUserByEmail(email: str):
        print("In UserController, method: getUserByEmail, variables: ", email)
        user = await UserService.getUserByEmail(email)
        return user