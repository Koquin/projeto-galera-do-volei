from fastapi import HTTPException
from services.UserService import UserService
from repositories.MatchRepository import MatchRepository
from repositories.AdhesionRepository import AdhesionRepository
from dtos.DtosAdhesion import RequestDto
from exceptions.MatchNotFoundException import MatchNotFoundException
from exceptions.UserNotFoundException import UserNotFoundException
from exceptions.RequestNotFoundException import RequestNotFoundException
from fastapi import HTTPException

class AdhesionService:

    @staticmethod
    async def createAdhesionRequest(matchId: int, emailFromToken: str):
        print("In AdhesionService, method: createAdhesionRequest, variables:", matchId, emailFromToken)

        match = await MatchRepository.getMatchById(matchId)
        if not match:
            print("Match not found, in: AdhesionService, method: createAdhesionRequest")
            raise MatchNotFoundException()

        organizerEmail = match["organizador"]["email"]

        user = await UserService.getUserByEmail(emailFromToken)
        if not user:
            print("User not found, in: AdhesionService, method: createAdhesionRequest")
            raise UserNotFoundException()

        newRequest = RequestDto(
            id=0,
            username=user["username"],
            profileLink=f"/users/{user['id']}",
            matchId=matchId
        )

        createdRequest = await AdhesionRepository.addRequest(organizerEmail, newRequest)
        return createdRequest

    @staticmethod
    async def getRequests(organizerEmail: str):
        print("In AdhesionService, method: getRequests, variable:", organizerEmail)
        try:
            requests = await AdhesionRepository.getRequestsByOrganizer(organizerEmail)

            if not requests:
                raise RequestNotFoundException()

            return [r.__dict__ for r in requests]

        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
        
    @staticmethod
    async def respondToRequest(self, organizerEmail: str, requestId: int, accepted: bool):
        print("In AdhesionService, method: respondToRequest, variables:", organizerEmail, requestId, accepted)

        request = await AdhesionRepository.getRequestById(organizerEmail, requestId)
        if not request:
            raise RequestNotFoundException()

        if accepted:
            match = await MatchRepository.getMatchById(request.matchId)
            if not match:
                raise Exception(f"Match with id {request.matchId} not found")

            if request.username not in match.players:
                match.players.append(request.username)

        request.responded = True
        request.accepted = accepted

        await self.adhesionRepository.updateRequest(organizerEmail, request)
        return request