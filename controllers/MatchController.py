from services.MatchService import MatchService
from dtos.DtosMatch import CreatingMatchDto
from exceptions.BodyNotFoundException import BodyNotFoundException
from fastapi import Header

class MatchController:
    @staticmethod
    async def listAllMatches():
        return await MatchService.listAllMatches()

    @staticmethod
    async def getMatchById(matchId: int):
        return await MatchService.getMatchById(matchId)

    @staticmethod
    async def createMatch(createMatchDto: CreatingMatchDto, authorization: str = Header(...)):
        print("In MatchController, method: createMatch, variables: ", createMatchDto, authorization)
        if not createMatchDto:
            raise BodyNotFoundException()

        match = await MatchService.createMatch(createMatchDto, authorization)
        return match

    from services.MatchService import MatchService

    @staticmethod
    async def deleteMatch(matchId: int, emailFromToken: str):
        return await MatchService.deleteMatch(matchId, emailFromToken)

    @staticmethod
    async def getMatchesBySituacao(situacao: int):
        return await MatchService.getMatchesBySituacao(situacao)

    @staticmethod
    async def updateMatchSituation(matchId: int, situacao: int, authorization: str):
        print("In MatchController, method: updateMatchSituation, variables:", matchId, situacao, authorization)
        return await MatchService.updateMatchSituation(matchId, situacao, authorization)