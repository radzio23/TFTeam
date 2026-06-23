from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.endpoints import admin, comp, champions, items

URI = "bolt://neo4j:7687"
AUTH = ("neo4j", "password")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(admin.router)
app.include_router(comp.router)
app.include_router(items.router)
app.include_router(champions.router)

@app.get("/")
def root():
    return {"message": "ok"}