from fastapi import HTTPException

class InvalidTokenException(HTTPException):
    def __init__(self, detail: str = "Token is invalid"):
        print("Raising InvalidTokenException with detail:", detail)
        super().__init__(status_code=401, detail=detail)