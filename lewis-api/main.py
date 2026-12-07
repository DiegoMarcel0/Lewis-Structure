from fastapi import FastAPI


app = FastAPI(
    title="Lewis Structures API",
    version="0.1.0",
)




@app.get("/")
def read_root():
    return {"message": "¡Hola! API funcionando correctamente"}


