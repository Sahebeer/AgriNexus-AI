from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Backend Connected Successfully ✅",
        "version": "1.0.0"
    }


@app.get("/farms")
def get_farms():
    return [
        {
            "id": 1,
            "name": "Saheb's Farm",
            "crop": "Rice"
        }
    ]