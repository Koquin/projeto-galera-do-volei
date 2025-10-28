from exceptions.InvalidTokenException import InvalidTokenException

class TokenUtils:

    @staticmethod
    def getEmailFromToken(authorization: str) -> str:
        print("In TokenUtils, method: getEmailFromToken, variables:", authorization)
        if not authorization or not isinstance(authorization, str):
            raise InvalidTokenException("Authorization header missing or invalid")

        tokenShortened = authorization.replace("Bearer ", "")
        if not tokenShortened.startswith("token_for_"):
            raise InvalidTokenException("Invalid token format")

        email = tokenShortened.replace("token_for_", "")
        return email
