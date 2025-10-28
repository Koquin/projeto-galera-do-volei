from fastapi import HTTPException

class TokenNotFoundException(HTTPException):
    def __init__(self, detail: str = "Error authenticating, token not found"):
        print("Raising TokenNotFoundException with detail:", detail)
        super().__init__(status_code=400, detail=detail)