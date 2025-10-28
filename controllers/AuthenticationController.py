from dtos.DtosLogin import LoginDto
from dtos.DtosRegister import RegisterUserDto
from services.AuthenticationService import AuthenticationService
from services.UserService import UserService
from exceptions.UserConflictException import UserConflictException
from exceptions.InternalServerErrorException import InternalServerError
from exceptions.BodyNotFoundException import BodyNotFoundException
from exceptions.TokenNotFoundException import TokenNotFoundException

class AuthenticationController:
    @staticmethod
    async def registerUser(registerUserDto: RegisterUserDto):
        print("In AuthenticationController, method: registerUser, variables:", registerUserDto)

        if not registerUserDto:
            raise BodyNotFoundException()

        existingUser = await UserService.getUserByEmail(registerUserDto.email)
        if existingUser:
            print("User already exists, raising ConflictException")
            raise UserConflictException()

        createdUser = await UserService.createUser(registerUserDto)
        if not createdUser:
            raise InternalServerError("Failed to create user")

        return {"message": "User created successfully!"}

    async def loginUser(loginDto: LoginDto):
        print("In AuthenticationController, method: loginUser, variables: ", loginDto)
        if not loginDto:
            print("In AuthenticationController, method: loginUser, loginDto is None, raising BodyNotFoundException")
            raise BodyNotFoundException()
        token = await AuthenticationService.authenticateUser(loginDto)
        if not token:
            print("In AuthenticationController, method: loginUser, token is None, raising TokenNotFoundException")
            raise TokenNotFoundException()
        return token
