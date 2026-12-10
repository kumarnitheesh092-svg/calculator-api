from fastapi import FastAPI

# imports of routers go here, one per feature
from app.api.routes import addition

app = FastAPI(
    title="Calculator API",
    description="Addition, subtraction, multiplication and division with GET and POST.",
    version="1.0.0",
)

PREFIX = "/api/v1"

# include_router lines go here, one per feature
app.include_router(addition.router, prefix=PREFIX)


@app.get("/", tags=["health"])
def health():
    return {"status": "ok", "docs": "/docs"}