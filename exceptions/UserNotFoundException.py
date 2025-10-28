from fastapi import HTTPException

class UserNotFoundException(HTTPException):
    def __init__(self, detail: str = "Error: User not found"):
        print("Raising UserNotFoundException with detail:", detail)
        super().__init__(status_code=404, detail=detail)