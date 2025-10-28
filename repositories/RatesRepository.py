from dtos.DtosRating import RateDto
from exceptions.RatingConflictException import RatingConflictException

class RateRepository:
    rates = []  # lista de RateDto

    @staticmethod
    async def createRate(rate: RateDto):
        for r in RateRepository.rates:
            if r.idRater == rate.idRater and r.idRated == rate.idRated:
                raise RatingConflictException()
        
        newId = max([r.id for r in RateRepository.rates], default=0) + 1
        rate.id = newId
        RateRepository.rates.append(rate)
        return rate

    @staticmethod
    async def listRates(idRated: int = None):
        if idRated is not None:
            filtered = [r for r in RateRepository.rates if r.idRated == idRated]
            return filtered
        return RateRepository.rates

    @staticmethod
    async def getRateById(rateId: int):
        for r in RateRepository.rates:
            if r.id == rateId:
                return r
        return None

    @staticmethod
    async def deleteRate(rateId: int):
        for i, r in enumerate(RateRepository.rates):
            if r.id == rateId:
                del RateRepository.rates[i]
                return True
        return False
