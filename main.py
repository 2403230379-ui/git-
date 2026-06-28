from fastapi import FastAPI


app = FastAPI(
    title="API System",
    description="API service to print Hello World",
    version="1.0.0"
)


@app.get("/")
def read_root():
    return {"Hello": "World"}