from repositories.MatchRepository import MatchRepository
from services.UserService import UserService
from dtos.DtosMatch import CreatingMatchDto
from exceptions.UserNotFoundException import UserNotFoundException
from utils.TokenUtils import TokenUtils
from repositories.UserRepository import UserRepository
from exceptions.MatchNotFoundException import MatchNotFoundException
from exceptions.NotOrganizerException import NotOrganizerException

class MatchService:
    @staticmethod
    async def listAllMatches():
        print("In MatchService, method: listAllMatches")
        return await MatchRepository.getAllMatches()

    @staticmethod
    async def getMatchById(matchId: int):
        print("In MatchService, method: getMatchById, variables: ", matchId)
        return await MatchRepository.getMatchById(matchId)

    @staticmethod
    async def createMatch(matchDto, authorization: str):
        print("In MatchService, method: createMatch, variables:", matchDto, authorization)

        emailFromToken = TokenUtils.getEmailFromToken(authorization)
        print("Email from token:", emailFromToken)

        user = await UserRepository.getUserByEmail(emailFromToken)
        if not user:
            print("User not found, in: MatchService, method: createMatch")
            raise UserNotFoundException()

        matchData = matchDto.model_dump(exclude_none=True)
        matchData["organizador"] = {
            "player": user["username"],
            "id": user["id"],
            "email": user["email"]
        }

        createdMatch = await MatchRepository.createMatch(matchData)

        print("Match successfully created:", createdMatch)
        return createdMatch
    
    @staticmethod
    async def deleteMatch(matchId: int, authorization: str):
        print("In MatchService, method: deleteMatch, variables:", matchId, authorization)

        email = TokenUtils.getEmailFromToken(authorization)
        print("In MatchService, extracted email:", email)

        user = await UserService.getUserByEmail(email)
        if not user:
            print("User not found, in: MatchService, method: deleteMatch")
            raise UserNotFoundException()

        match = await MatchRepository.getMatchById(matchId)
        if not match:
            print("Match not found, in: MatchService, method: deleteMatch")
            raise MatchNotFoundException()

        if match["organizador"]["player"] != user["username"]:
            print("User is not the organizer of the match, in: MatchService, method: deleteMatch, user:", user["username"], "organizer:", match["organizador"]["player"])
            raise NotOrganizerException()

        await MatchRepository.deleteMatch(matchId)
        print(f"In MatchService, match {matchId} deleted successfully")

        return {"message": f"Match {matchId} deleted successfully"}
    
    @staticmethod
    async def getMatchesBySituacao(situacao: int):
        print("In MatchService, method: getMatchesBySituacao, variables: ", situacao)
        return await MatchRepository.getMatchesBySituacao(situacao)

    @staticmethod
    async def updateMatchSituation(matchId: int, situacao: int, authorization: str):
        print("In MatchService, method: updateMatchSituation, variables:", matchId, situacao, authorization)

        email = TokenUtils.getEmailFromToken(authorization)
        print("Email extraído do token:", email)

        user = await UserService.getUserByEmail(email)
        if not user:
            raise UserNotFoundException()

        match = await MatchRepository.getMatchById(matchId)
        if not match:
            raise MatchNotFoundException()

        if match["organizador"]["player"] != user["username"]:
            print("User is not the organizer of the match. Organizer:", match["organizador"]["player"], "User:", user["username"])
            raise NotOrganizerException()

        match["situacao"] = situacao
        updatedMatch = await MatchRepository.updateMatch(matchId, match)
        print("Match updated successfully:", updatedMatch)

        return updatedMatch