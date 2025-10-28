from fastapi import HTTPException

class InternalServerError(HTTPException):
    def __init__(self, detail: str = "Error on server"):
        print("Raising InternalServerError with detail:", detail)
        super().__init__(status_code=400, detail=detail)