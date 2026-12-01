from fastapi import FastAPI

app = FastAPI(title="HR Policy RAG API")


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
