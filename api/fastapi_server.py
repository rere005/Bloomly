from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pymysql.cursors


app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_connection():

    connection = pymysql.connect(
        host="127.0.0.1",
        user="bloomly_user",
        password="Rama@20052005@Rama",
        database="bloomly",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )

    return connection


@app.get("/bouquets")
def get_bouquets():

    connection = get_connection()

    with connection:

        with connection.cursor() as cursor:

            cursor.execute(
                "SELECT * FROM Bouquets"
            )

            bouquets = cursor.fetchall()

    return {
        "bouquets": bouquets
    }


@app.get("/bouquets/{bouquet_id}")
def get_bouquet(
    bouquet_id: int
):

    connection = get_connection()

    with connection:

        with connection.cursor() as cursor:

            cursor.execute(
                """
                SELECT *
                FROM Bouquets
                WHERE bouquet_id = %s
                """,
                (
                    bouquet_id,
                )
            )

            bouquet = cursor.fetchone()

    return {
        "bouquet": bouquet
    }