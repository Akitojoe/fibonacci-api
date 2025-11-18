from fastapi import FastAPI, HTTPException
from logic import fibonacci

# Erstelle die FastAPI-Anwendung
app = FastAPI(title="Fibonacci-API")

# Definiere einen Endpoint: GET /fibonacci?limit=10
@app.get("/fibonacci")
def get_fibonacci(limit: int = 10):
    """
    API-Endpoint:
    - URL: /fibonacci?limit=10
    - Query-Parameter: limit (wie viele Zahlen)
    """

    # einfache Prüfung der Eingabe
    if limit < 1 or limit > 10000:
        raise HTTPException(
            status_code=400,
            detail="limit muss zwischen 1 und 10000 sein"
        )

    sequence = fibonacci(limit)
    return {
        "limit": limit,
        "sequence": sequence
    }
