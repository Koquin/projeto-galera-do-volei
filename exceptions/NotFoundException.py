from fastapi import HTTPException

class NotFoundException(HTTPException):
    def __init__(self, detail: str = "Not found"):
        print("Raising NotFoundException with detail:", detail)
        super().__init__(status_code=404, detail=detail)