from fastapi import HTTPException

class MatchNotFoundException(HTTPException):
    def __init__(self, detail: str = "Match not found"):
        print("Raising MatchNotFoundException with detail:", detail)
        super().__init__(status_code=404, detail=detail)