from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routes import auth_routes, task_routes

# create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# CORS (required for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# register routes
app.include_router(auth_routes.router)
app.include_router(task_routes.router)

@app.get("/")
def home():
    return {"message": "Backend running 🚀"}