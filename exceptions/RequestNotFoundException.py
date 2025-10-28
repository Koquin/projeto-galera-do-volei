from fastapi import HTTPException

class RequestNotFoundException(HTTPException):
    def __init__(self, detail: str = "Request not found"):
        print("Raising RequestNotFoundException with detail:", detail)
        super().__init__(status_code=404, detail=detail)
