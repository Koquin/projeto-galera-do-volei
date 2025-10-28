from repositories.UserRepository import UserRepository
from dtos.DtosLogin import LoginDto
from exceptions.UserNotFoundException import UserNotFoundException
from exceptions.InvalidPasswordException import InvalidPasswordException
class AuthenticationService:
    @staticmethod
    def hashPassword(password: str) -> str:
        return "hashed_" + password

    @staticmethod
    def verifyPassword(passwordBeingVerified: str, hashedPassword: str) -> bool:
        print("Verifying password, variables: ", "password: " + passwordBeingVerified, "hashed: " + hashedPassword)
        print("Expected hashed: ", passwordBeingVerified)
        return hashedPassword == passwordBeingVerified
    
    @staticmethod
    async def authenticateUser(loginDto: LoginDto):
        user = await UserRepository.getUserByEmail(loginDto.email)
        hashedPassword = AuthenticationService.hashPassword(loginDto.password)
        loginDto.password = hashedPassword
        print("In AuthenticationService, method: authenticateUser, variables: ", loginDto, hashedPassword)
        if not user:
            print("User not found, in: AuthenticationService, method: authenticateUser")
            raise UserNotFoundException()
        if not AuthenticationService.verifyPassword(loginDto.password, user["password"]):
            print("Password verification failed, in: AuthenticationService, method: authenticateUser")
            print("Variables: ", loginDto.password, user["password"])
            raise InvalidPasswordException()
        
        return "token_for_" + loginDto.email
    
    
