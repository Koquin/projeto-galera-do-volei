from fastapi import HTTPException, status
from services.AdhesionService import AdhesionService

class AdhesionController:

    @staticmethod
    async def createAdhesionRequest(matchId: int, emailFromToken: str):
        print("In AdhesionController, method: createAdhesionRequest, variables:", matchId, emailFromToken)
        try:
            result = await AdhesionService.createAdhesionRequest(matchId, emailFromToken)
            return {"message": "Pedido de adesão enviado com sucesso.", "request": result}
        except HTTPException:
            raise
        except Exception as e:
            print("Error in AdhesionController:", e)
            raise HTTPException(status_code=500, detail=str(e))
        
    @staticmethod
    async def getAllRequests(email: str):
        print("In AdhesionController, method: listAllRequests, variable:", email)
        try:
            return await AdhesionService.getRequests(email)
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    @staticmethod
    async def getRequestById(requestId: int, email: str):
        print("In AdhesionController, method: getRequestById, variables:", requestId, email)
        try:
            return await AdhesionService.getRequestById(requestId, email)
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))


    @staticmethod
    async def respondToRequest(requestId: int, response: int, email: str):
        print("In AdhesionController, method: respondToRequest, variables:", requestId, response, email)
        try:
            return await AdhesionService.respondToRequest(requestId, response, email)
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
