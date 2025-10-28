from fastapi import APIRouter, HTTPException, Depends, status
from controllers.RateController import RateController
from middlewares.verifyTokenMiddleware import verifyTokenMiddleware
from utils.TokenUtils import TokenUtils
from services.UserService import UserService
from dtos.DtosRating import CreatePlayerRatingDto

router = APIRouter(
    prefix="/rates",
    tags=["Rates"]
)

#Criar avaliação
@router.post("/", status_code=status.HTTP_201_CREATED)
async def createRate(rateBody: CreatePlayerRatingDto, token: str = Depends(verifyTokenMiddleware)):
    print("In RatesRouter, endpoint: createRate, variables:", rateBody, token)
    try:
        raterEmail = TokenUtils.getEmailFromToken(token)
        rater = await UserService.getUserByEmail(raterEmail)
        print("Rater found:", rater)
        print("Creating rate with data:", rateBody)
        return await RateController.createRate(
            raterId=rater["id"],
            idRated=rateBody.idRated,
            nota=rateBody.nota,
            avaliacao=rateBody.avaliacao
        )
    except HTTPException:
        print("HTTPException occurred")
        raise
    except Exception as e:
        print("Exception occurred:", str(e))
        raise HTTPException(status_code=500, detail=str(e))

#Listar avaliações
@router.get("/", status_code=status.HTTP_200_OK)
async def listRates(idRated: int = None, token: str = Depends(verifyTokenMiddleware)):
    print("In RatesRouter, endpoint: listRates, variables:", idRated, token)
    try:
        return await RateController.listRates(idRated)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

#Buscar avaliação por ID
@router.get("/{rateId}", status_code=status.HTTP_200_OK)
async def getRateById(rateId: int, token: str = Depends(verifyTokenMiddleware)):
    print("In RatesRouter, endpoint: getRateById, variables:", rateId, token)
    try:
        return await RateController.getRateById(rateId)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

#Deletar avaliação
@router.delete("/{rateId}", status_code=status.HTTP_204_NO_CONTENT)
async def deleteRate(rateId: int, token: str = Depends(verifyTokenMiddleware)):
    print("In RatesRouter, endpoint: deleteRate, variables:", rateId, token)
    try:
        await RateController.deleteRate(rateId)
        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
