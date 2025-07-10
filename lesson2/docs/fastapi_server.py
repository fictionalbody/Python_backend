from fastapi import FastAPI, HTTPException

app = FastAPI()


CURRENCIES = {
    840: {"rateBuy": 36.67, "rateSell": 37.4},
    978: {"rateBuy": 39.5, "rateSell": 40.4008},
}

CODES = {
    "USD": 840,
    "EUR": 978,
}


@app.get("/")
def root():
    return {"message": "Hello World"}


@app.get("/currency/{currency_code}")
def get_currency(currency_code: str):
    if currency_code not in CODES:
        raise HTTPException(status_code=404, detail=f"{currency_code} not found")

    number = CODES[currency_code]

    return CURRENCIES[number]


# uvicorn fastapi_server:app --reload
