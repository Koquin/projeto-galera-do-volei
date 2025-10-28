from fastapi import APIRouter, HTTPException, Depends, Query
from controllers.MatchController import MatchController
from dtos.DtosMatch import CreatingMatchDto as CreateMatchDto
from middlewares.verifyTokenMiddleware import verifyTokenMiddleware
from utils.TokenUtils import TokenUtils
from fastapi import status
from controllers.AdhesionController import AdhesionController

router = APIRouter(
    prefix="/matches",
    tags=["Matches"],
)

#Listar todas as partidas
@router.get("/", status_code=status.HTTP_200_OK)
async def listAllMatches(
    situacao: int = Query(None),
    token: str = Depends(verifyTokenMiddleware)
):
    try:
        email = TokenUtils.getEmailFromToken(token)
        if situacao is not None:
            matches = await MatchController.getMatchesBySituacao(situacao)
        else:
            matches = await MatchController.listAllMatches()

        if not matches:
            raise HTTPException(status_code=404, detail="No matches found")

        return matches
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

#Buscar partida por ID
@router.get("/{matchId}", status_code=status.HTTP_200_OK)
async def getMatchById(
    matchId: int,
    token: str = Depends(verifyTokenMiddleware)
):
    try:
        email = TokenUtils.getEmailFromToken(token)
        match = await MatchController.getMatchById(matchId)
        if not match:
            raise HTTPException(status_code=404, detail="Match not found")
        return match
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
#Criar partida
@router.post("/")
async def createMatch(
    matchDto: CreateMatchDto,
    authorization: str = Depends(verifyTokenMiddleware)
):
    print("In Match Router, method: createMatch, variables: ", matchDto, authorization)
    try:
        createdMatch = await MatchController.createMatch(matchDto, authorization)
        return createdMatch
    except Exception as e:
        print("Error in Match Router, method: createMatch, error: ", str(e))
        raise HTTPException(status_code=500, detail=str(e))

#Deletar partida
@router.delete("/{matchId}")
async def deleteMatch(matchId: int, authorization: str = Depends(verifyTokenMiddleware)):
    try:
        await MatchController.deleteMatch(matchId, authorization)
        return {"message": f"Match {matchId} deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
#Atualizar situação da partida
@router.put("/{matchId}")
async def updateMatchSituation(
    matchId: int,
    body: dict,
    authorization: str = Depends(verifyTokenMiddleware)
):
    try:
        if "situacao" not in body:
            raise HTTPException(status_code=400, detail="Missing 'situacao' field")

        updatedMatch = await MatchController.updateMatchSituation(matchId, body["situacao"], authorization)
        return updatedMatch

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
#Fazer pedido de adesão em uma partida
@router.post("/{matchId}/requests", status_code=status.HTTP_201_CREATED)
async def createAdhesionRequest(matchId: int, token: str = Depends(verifyTokenMiddleware)):
    print("In AdhesionRouter, endpoint: createAdhesionRequest, variables:", matchId, token)
    try:
        email = TokenUtils.getEmailFromToken(token)
        return await AdhesionController.createAdhesionRequest(matchId, email)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

