from fastapi import FastAPI, Body, Path, Query, HTTPException
from pydantic import BaseModel, Field
from typing import Annotated

app = FastAPI()


videojuegos_jugados = [
    {"id": 1, "titulo": "Elden Ring", "genero": "RPG", "anio": 2022},
    {"id": 2, "titulo": "Hollow Knight", "genero": "Metroidvania", "anio": 2017},
    {"id": 3, "titulo": "Doom Eternal", "genero": "FPS", "anio": 2020},
]


class Videojuego(BaseModel):

    id: Annotated[
        int,
        Field(gt=0, description="El id debe ser mayor a 0")
    ]

    titulo: Annotated[
        str,
        Field(min_length=2, max_length=50)
    ]

    genero: Annotated[
        str,
        Field(min_length=3, max_length=30)
    ]

    anio: Annotated[
        int,
        Field(gt=1970, lt=2030)
    ]

@app.get(
    "/juegos",
    response_model=list[Videojuego]
)
def obtener_juegos():

    return videojuegos_jugados


@app.get(
    "/juegos/{juego_id}",
    response_model=Videojuego,
    responses={
        404: {"description": "Juego no encontrado"}
    }
)
def obtener_juego_por_id(

    juego_id: Annotated[
        int,
        Path(gt=0, description="El ID debe ser mayor a 0")
    ]

):

    for juego in videojuegos_jugados:

        if juego["id"] == juego_id:
            return juego

    raise HTTPException(
        status_code=404,
        detail="Juego no encontrado"
    )


@app.post(
    "/juegos",
    response_model=Videojuego,
    status_code=201
)
def crear_juego(

    nuevo_juego: Annotated[
        Videojuego,
        Body(
            example={
                "id": 4,
                "titulo": "Minecraft",
                "genero": "Sandbox",
                "anio": 2011
            }
        )
    ]

):

    videojuegos_jugados.append(nuevo_juego.model_dump())

    return nuevo_juego




@app.put(
    "/juegos/{juego_id}",
    response_model=Videojuego,
    responses={
        404: {"description": "Juego no encontrado"}
    }
)
def actualizar_juego(

    juego_id: Annotated[
        int,
        Path(gt=0)
    ],

    datos_actualizados: Videojuego

):

    for index, juego in enumerate(videojuegos_jugados):

        if juego["id"] == juego_id:

            videojuegos_jugados[index] = datos_actualizados.model_dump()

            return videojuegos_jugados[index]

    raise HTTPException(
        status_code=404,
        detail="No se encontró el juego"
    )


@app.delete(
    "/juegos/{juego_id}",
    responses={
        404: {"description": "Juego no encontrado"}
    }
)
def eliminar_juego(

    juego_id: Annotated[
        int,
        Path(gt=0, description="ID del juego a eliminar")
    ]

):

    for index, juego in enumerate(videojuegos_jugados):

        if juego["id"] == juego_id:

            eliminado = videojuegos_jugados.pop(index)

            return {
                "mensaje": "Juego eliminado",
                "juego": eliminado
            }

    raise HTTPException(
        status_code=404,
        detail="ID no encontrado"
    )