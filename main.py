from fastapi import FastAPI
from routers.AuthRouter import router as AuthRouter
from routers.UserRouter import router as UserRouter
from routers.MatchRouter import router as MatchRouter
from routers.RatesRouter import router as RatesRouter
from routers.AdhesionRouter import router as AdhesionRouter
app = FastAPI(title="API de Autenticação", version="1.0.0")

app.include_router(AuthRouter)
app.include_router(UserRouter)
app.include_router(MatchRouter)
app.include_router(RatesRouter)
app.include_router(AdhesionRouter)
@app.get("/")
def root():
    return {"message": "API Online!"}
