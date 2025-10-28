from fastapi import HTTPException
class RequestConflictException(HTTPException):
    def __init__(self, detail: str = "Request already exists"):
        super().__init__(status_code=409, detail=detail)
