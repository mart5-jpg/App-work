from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/bee")
def Bee():
    return {"title": "Bee movie"}

@app.get("/menu")
def Menu():
    return {
        "main":'steak',
        'side':'mash',
        'desert':'crembrule',
        'optional snack':'jiz cake'
        }

@app.get('/User')
def User():
    return {
        'name':'mart8',
        'email':'mart8@example.com',
        'password':'daudz gribi puisīt',
        'age':'idk',
        'storage':'20B left',
        'city':'Kaut kur Latvijā',
        'qualy':'profesional sechs sieben offender'
    }
