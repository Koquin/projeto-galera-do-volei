from services.RateService import RateService

class RateController:

    @staticmethod
    async def createRate(raterId: int, idRated: int, nota: int, avaliacao: str):
        print("In RateController, method: createRate, variables:", raterId, idRated, nota, avaliacao)
        return await RateService.createRate(raterId, idRated, nota, avaliacao)

    @staticmethod
    async def listRates(idRated: int = None):
        print("In RateController, method: listRates, variables:", idRated)
        return await RateService.listRates(idRated)

    @staticmethod
    async def getRateById(rateId: int):
        print("In RateController, method: getRateById, variables:", rateId)
        return await RateService.getRateById(rateId)

    @staticmethod
    async def deleteRate(rateId: int):
        print("In RateController, method: deleteRate, variables:", rateId)
        return await RateService.deleteRate(rateId)
