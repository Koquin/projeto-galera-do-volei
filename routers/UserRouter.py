from fastapi import APIRouter, HTTPException, Depends
from controllers.UserController import UserController
from dtos.DtosUser import UserDataEditDto
from middlewares.verifyTokenMiddleware import verifyTokenMiddleware
from exceptions.UserNotFoundException import UserNotFoundException
from utils.TokenUtils import TokenUtils
from fastapi import status

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

#Atualizar usuário
@router.put("/", status_code=status.HTTP_200_OK)
async def updateUser(updateUserDto: UserDataEditDto, token: str = Depends(verifyTokenMiddleware)):
    try:
        userEmail = TokenUtils.getEmailFromToken(token)
        # Pega o ID do usuário através do email
        user = await UserController.getUserByEmail(userEmail)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        updatedUser = await UserController.updateUser(user["id"], updateUserDto)
        if not updatedUser:
            raise HTTPException(status_code=404, detail="Failed to update user")
        return updatedUser
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

#Deletar usuário
@router.delete("/", status_code=status.HTTP_200_OK)
async def deleteUser(token: str = Depends(verifyTokenMiddleware)):
    try:
        userEmail = TokenUtils.getEmailFromToken(token)
        user = await UserController.getUserByEmail(userEmail)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        deletedUser = await UserController.deleteUser(user["id"])
        if not deletedUser:
            raise HTTPException(status_code=404, detail="Failed to delete user")
        return {
            "message": f"User {deletedUser['username']} deleted successfully",
            "deletedUser": deletedUser
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
#Buscar usuário por ID
@router.get("/{userId}", status_code=status.HTTP_200_OK)
async def getUserById(userId: int, token: str = Depends(verifyTokenMiddleware)):
    print("In UserRouter, endpoint: getUserById, variables:", userId, token)
    try:
        _ = TokenUtils.getEmailFromToken(token)
        user = await UserController.getUserById(userId)
        if not user:
            raise UserNotFoundException()
        return user
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))