from fastapi import HTTPException

class InvalidPasswordException(HTTPException):
    def __init__(self, detail: str = "Password is invalid"):
        print("Raising InvalidPasswordException with detail:", detail)
        super().__init__(status_code=401, detail=detail)