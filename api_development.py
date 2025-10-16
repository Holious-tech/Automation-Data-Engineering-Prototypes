from fastapi import FastAPI
from data_modeling import Session, User

app = FastAPI()

@app.get('/users')
def get_users():
    session = Session()
    users = session.query(User).all()
    return [{"id": u.id, "name": u.name} for u in users]

@app.post('/users')
def create_user(name: str):
    session = Session()
    new_user = User(name=name)
    session.add(new_user)
    session.commit()
    return {"id": new_user.id, "name": new_user.name}

# Demo run
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
