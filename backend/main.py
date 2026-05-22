from fastapi import FastAPI

from backend.ai_routes import router as ai_router

from database.appointments import appointments

app = FastAPI()

app.include_router(ai_router)


@app.get("/")
def health():

    return {
        "status": "running"
    }


@app.get("/appointments")
def get_appointments():

    return {
        "appointments": appointments
    }