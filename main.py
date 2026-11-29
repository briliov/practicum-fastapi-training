"""Minimal FastAPI web application."""

from fastapi import FastAPI
import uvicorn

app = FastAPI()


@app.get('/')
async def read_root() -> dict[str, str]:
    """Return a welcome message."""
    return {'Hello': 'FastAPI'}


if __name__ == '__main__':
    uvicorn.run('main:app', reload=True)
