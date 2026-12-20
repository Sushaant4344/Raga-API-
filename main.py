from fastapi import FastAPI
from pydantic import BaseModel
# Create a FastAPI instance
app = FastAPI()

# Sample data for films to demonstrate the API functionality
films = [
    {"id": 1, "title": "Dilwale Dulhania Le Jayenge", "language": "hindi", "year": 1995},
    {"id": 2, "title": "Roja", "language": "tamil", "year": 1992},
    {"id": 3, "title": "Baahubali: The Beginning", "language": "telugu", "year": 2015},
    {"id": 4, "title": "Lagaan", "language": "hindi", "year": 2001},
    {"id": 5, "title": "Manichitrathazhu", "language": "malayalam", "year": 1993},
]

class FilmCreate(BaseModel):
    title: str
    language: str
    year: int


class FilmResponse(FilmCreate):
    id: int


class SongCreate(BaseModel):
    title: str
    film_id: int
    language: str
    year: int | None = None


class SongResponse(SongCreate):
    id: int

class Film(BaseModel):
    id: int
    title: str
    language: str
    year: int

# Define a route to get all films
@app.get("/films")
async def get_films():
    return Film

# Define a route to get the status
@app.get("/status")
async def get_status():
    return {"status": "ok"}

#Creating an endpoint to retreive film data
@app.get("/films/{film_id}")
async def get_film(film_id: int):
    for film in films:
        if film["id"] == film_id:
            return film
    return {"error": "Film not found"}

@app.get("/films", response_model=list[FilmResponse])
def get_films():
    return films


@app.post("/films", response_model=FilmResponse, status_code=201)
def create_film(film: FilmCreate):
    new_film = {"id": max((f["id"] for f in films), default=0) + 1, **film.model_dump()}
    films.append(new_film)
    return new_film