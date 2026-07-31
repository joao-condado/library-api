from fastapi import FastAPI

app = FastAPI()

usernames=[]

@app.get("/")
def root():
    return {"Name": "Johannes_Baptist"}

# @app.post("/add_book")
# def create_book(book: ):
    

@app.post("/teste")
def create_username(username: str):
    usernames.append(username)
    return usernames