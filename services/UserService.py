from services.AuthenticationService import AuthenticationService
from dtos.DtosRegister import RegisterUserDto
from repositories.UserRepository import UserRepository
from exceptions.UserNotFoundException import UserNotFoundException
class UserService:

    @staticmethod
    def createUser(registerUserDto: RegisterUserDto):
        hashedPassword = AuthenticationService.hashPassword(registerUserDto.password)
        registerUserDto.password = hashedPassword
        print("in UserService, method: createUser, variables: ", registerUserDto, hashedPassword)
        newUser = UserRepository.createUser(registerUserDto)
        return newUser

    @staticmethod
    async def updateUser(userId: int, updateUserDto):
        print("In UserService, method: updateUser, variables: ", userId, updateUserDto)
        user = await UserRepository.getUserById(userId)
        if not user:
            raise UserNotFoundException()

        updatedData = updateUserDto.model_dump(exclude_none=True)

        if "password" in updatedData:
            updatedData["password"] = AuthenticationService.hashPassword(updatedData["password"])

        updatedUser = await UserRepository.updateUser(userId, updatedData)
        return updatedUser
    
    @staticmethod
    async def deleteUser(userId: int):
        user = await UserRepository.getUserById(userId)
        if not user:
            return None
        deletedUser = await UserRepository.deleteUser(userId)
        return deletedUser
    
    @staticmethod
    async def getUserByEmail(email: str):
        print("In UserService, method: getUserByEmail, variables: ", email)
        user = await UserRepository.getUserByEmail(email)
        return user
    
    @staticmethod
    async def getUserById(userId: int):
        user = await UserRepository.getUserById(userId)
        return user
    
    @staticmethod
    async def getUserByEmail(email: str):
        print("In UserService, method: getUserByEmail, variables: ", email)
        user = await UserRepository.getUserByEmail(email)
        return user