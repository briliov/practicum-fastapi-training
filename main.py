"""Minimal FastAPI web application."""

from enum import StrEnum
from typing import Annotated

from fastapi import FastAPI, Path, Query
import uvicorn


class EducationLevel(StrEnum):
    SECONDARY = 'Среднее образование'
    SPECIAL = 'Среднее специальное образование'
    HIGHER = 'Высшее образование'


app = FastAPI()


@app.get('/me', tags=['special methods'], summary='Приветствие автора')
async def hello_author() -> dict[str, str]:
    return {'Hello': 'dear author'}


@app.get(
    '/{name}',
    tags=['common methods'],
    summary='Общее приветствие',
    response_description='Полная строка приветствия',
)
async def greetings(
    name: Annotated[
        str,
        Path(
            min_length=2,
            max_length=20,
            title='Полное имя',
            description='Можно вводить в любом регистре',
        ),
    ],
    surname: Annotated[str, Query(min_length=2, max_length=50)],
    age: Annotated[int | None, Query(gt=4, lt=100)] = None,
    is_staff: Annotated[bool, Query(alias='is-staff')] = False,
    education_level: Annotated[
        EducationLevel | None, Query(alias='education-level')
    ] = None,
) -> dict[str, str]:
    """
    Приветствие пользователя:

    - **name**: имя
    - **surname**: фамилия
    - **age**: возраст (опционально)
    - **is_staff**: является ли пользователь сотрудником
    - **education_level**: уровень образования (опционально)
    """
    result = f'{name} {surname}'
    result = result.title()
    if age is not None:
        result += ', ' + str(age)
    if education_level is not None:
        result += ', ' + education_level.lower()

    if is_staff:
        result += ', сотрудник'
    return {'Hello': result}


if __name__ == '__main__':
    uvicorn.run('main:app', reload=True)
