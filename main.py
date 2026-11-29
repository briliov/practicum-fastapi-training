"""Minimal FastAPI web application."""

from fastapi import FastAPI
import uvicorn

app = FastAPI()


@app.get('/me')
async def hello_author() -> dict[str, str]:
    return {'Hello': 'dear author'}


@app.get('/{name}')
async def greetings(name: str, surname: str, age: int) -> dict[str, str]:
    return {'Hello': name.capitalize()}


if __name__ == '__main__':
    uvicorn.run('main:app', reload=True)
