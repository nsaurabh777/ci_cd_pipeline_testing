from fastapi import FastAPI

app = FastAPI(title="CI/CD Demo API")


@app.get("/health")
def read_health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/hello/{name}")
def read_hello(name: str) -> dict[str, str]:
    return {"message": f"Hello, {name}!"}

