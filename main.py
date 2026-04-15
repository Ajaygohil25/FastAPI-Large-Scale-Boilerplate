from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.api_router import api_router
from app.exception.handlers import add_exception_handlers



app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



add_exception_handlers(app=app)
app.include_router(api_router)


@app.get("/health-check")
async def root():
    return {"message": "Hello World"}
