from  fastapi import FastAPI
from apps.ingredients.routes.router import ingredients_router
app = FastAPI()

app.include_router(ingredients_router)
