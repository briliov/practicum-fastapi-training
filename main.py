"""Minimal FastAPI web application."""

from fastapi import FastAPI
import uvicorn

app = FastAPI()


@app.get('/me')
async def hello_author() -> dict[str, str]:
    return {'Hello': 'dear author'}


@app.get('/{name}')
async def greetings(
    name: str,
    surname: str,
    age: int | None = None,
    is_staff: bool = False,
) -> dict[str, str]:
    result = f'{name} {surname}'
    result = result.title()
    if age is not None:
        result += ', ' + str(age)
    if is_staff:
        result += ', сотрудник'
    return {'Hello': result}


if __name__ == '__main__':
    uvicorn.run('main:app', reload=True)
