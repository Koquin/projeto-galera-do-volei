from fastapi import HTTPException

class UserConflictException(HTTPException):
    def __init__(self, detail: str = "Email already exists"):
        print("Raising UserConflictException with detail:", detail)
        super().__init__(status_code=409, detail=detail)