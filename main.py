from fastapi import FastAPI
from src.routes.ProductRoute import productRoutes
from src.routes.UserRoute import UserRoute

app = FastAPI(
    title="FastApi Crash course.",
    description="We are going to learn all important topics of fastapi."
)

@app.get("/home")
def home():
    return {
        "message": "Welcome to FastAPI crash course"
    }

####! CRUD API's -> Products - Json File
app.include_router(productRoutes, prefix="/products")
app.include_router(UserRoute, prefix="/users")

