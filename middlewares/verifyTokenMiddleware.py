from fastapi import Header
from exceptions.TokenNotFoundException import TokenNotFoundException
from exceptions.InvalidTokenException import InvalidTokenException

def verifyTokenMiddleware(authorization: str = Header(...)):
    print("In verifyTokenMiddleware, variables: ", authorization)
    if not authorization:
        print("Authorization header not found, in: verifyTokenMiddleware, raising TokenNotFoundException")
        raise TokenNotFoundException()
    tokenShortened = authorization.replace("Bearer ", "")
    if not tokenShortened.startswith("token_for_"):
        print("Token is invalid, in: verifyTokenMiddleware, raising InvalidTokenException")
        raise InvalidTokenException()
    return authorization
    

    