from fastapi import APIRouter

ingredients_router = APIRouter(prefix='/ingredients', tags=['ingredients'])

@ingredients_router.get('/')
async def post_ingredient():
  print('LOL')
  return { "status": "OK" }

