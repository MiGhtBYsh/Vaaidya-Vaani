from fastapi import FastAPI

app = FastAPI(title="Vaaidya Vaani API")

@app.get("/")
def read_root():
    return {"message": "Welcome to Vaaidya Vaani API"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
