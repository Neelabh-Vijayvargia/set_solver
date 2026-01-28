from fastapi import FastAPI
from app.routes.solve import router as solve_router

app = FastAPI(title="Set Solver API")
app.include_router(solve_router, prefix="/v1", tags=["Solver"])

@app.get("/health")
def health():
    return {"ok": True}
