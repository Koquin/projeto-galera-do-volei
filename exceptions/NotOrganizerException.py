from fastapi import HTTPException

class NotOrganizerException(HTTPException):
    def __init__(self, detail: str = "Action forbidden: User is not the organizer"):
        print("Raising NotOrganizerException with detail:", detail)
        super().__init__(status_code=403, detail=detail)