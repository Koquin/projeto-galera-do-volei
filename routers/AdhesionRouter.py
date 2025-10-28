from fastapi import APIRouter, HTTPException, Depends
from controllers.AdhesionController import AdhesionController
from middlewares.verifyTokenMiddleware import verifyTokenMiddleware
from utils.TokenUtils import TokenUtils
from fastapi import status

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

#Listar todos os pedidos de adesão
@router.get("/", status_code=status.HTTP_200_OK)
async def listAllRequests(token: str = Depends(verifyTokenMiddleware)):
    try:
        email = TokenUtils.getEmailFromToken(token)
        return await AdhesionController.listAllRequests(email)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


#Buscar pedido de adesão por ID
@router.get("/{requestId}", status_code=status.HTTP_200_OK)
async def getRequestById(requestId: int, token: str = Depends(verifyTokenMiddleware)):
    try:
        email = TokenUtils.getEmailFromToken(token)
        return await AdhesionController.getRequestById(requestId, email)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


#Responder a um pedido de adesão
@router.post("/{requestId}/response", status_code=status.HTTP_200_OK)
async def respondToRequest(
    requestId: int,
    responseBody: dict,
    token: str = Depends(verifyTokenMiddleware)
):
    try:
        email = TokenUtils.getEmailFromToken(token)
        response = responseBody.get("response")

        if response not in (0, 1):  # apenas 0 ou 1 válidos
            raise HTTPException(status_code=400, detail="Invalid response value")

        return await AdhesionController.respondToRequest(requestId, response, email)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
