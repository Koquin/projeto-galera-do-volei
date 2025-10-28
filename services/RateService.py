from dtos.DtosRating import CreatePlayerRatingDto, RateDto
from repositories.RatesRepository import RateRepository
from exceptions.NotFoundException import NotFoundException

class RateService:

    @staticmethod
    async def createRate(raterId: int, idRated: int, nota: int, avaliacao: str):
        rateDto = RateDto(
            id=0,
            idRater=raterId,
            idRated=idRated,
            nota=nota,
            avaliacao=avaliacao
        )
        return await RateRepository.createRate(rateDto)

    @staticmethod
    async def listRates(idRated: int = None):
        rates = await RateRepository.listRates(idRated)
        if not rates:
            raise NotFoundException("No ratings found")
        return rates

    @staticmethod
    async def getRateById(rateId: int):
        rate = await RateRepository.getRateById(rateId)
        if not rate:
            raise NotFoundException("Rate not found")
        return rate

    @staticmethod
    async def deleteRate(rateId: int):
        deleted = await RateRepository.deleteRate(rateId)
        if not deleted:
            raise NotFoundException("Rate not found")
        return deleted
