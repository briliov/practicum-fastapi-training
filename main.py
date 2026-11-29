"""Minimal FastAPI web application."""

from fastapi import FastAPI
import uvicorn

app = FastAPI()


@app.get('/{name}')
async def greetings(name):
    return {'Hello': name}


if __name__ == '__main__':
    uvicorn.run('main:app', reload=True)
