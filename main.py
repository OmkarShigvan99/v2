from fastapi import FastAPI, Depends
from database.connection import getConnection
from pydantic import BaseModel

app = FastAPI()


class CreateStudent(BaseModel):
    name: str


@app.get("/")
def greet():
    return {"message": "Hello, World!"}


@app.get("/students")
def getStudents(db=Depends(getConnection)):
    cur = db.cursor()
    cur.execute("SELECT * FROM student")
    records = cur.fetchall()
    print(records)

    data = {}

    for record in records:
        data[record[0]] = {"id": record[0], "name": record[1]}

    return data


@app.post("/add")
def addStudent(data: CreateStudent, db=Depends(getConnection)):
    cur = db.cursor()
    insertQuery = "INSERT INTO student (name) VALUES(%s)"
    cur.execute(insertQuery, (data.name,))
    db.commit()
    return {"status": "OK"}


@app.delete("/delete/{id}")
def deleteStudent(id, db=Depends(getConnection)):
    cur = db.cursor()
    deleteQuery = f"DELETE FROM student where id = {id}"
    cur.execute(deleteQuery)
    db.commit()

    return {"status": "ok"}
