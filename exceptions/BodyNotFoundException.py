from fastapi import HTTPException

class BodyNotFoundException(HTTPException):
    def __init__(self, detail: str = "Request body not found"):
        print("Raising BodyNotFoundException with detail:", detail)
        super().__init__(status_code=400, detail=detail)