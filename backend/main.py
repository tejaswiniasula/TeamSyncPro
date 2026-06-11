from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import SessionLocal, engine
from models import Base, Member
import crud

Base.metadata.create_all(bind=engine)

app = FastAPI(title="TeamSync Pro API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

db = SessionLocal()

if db.query(Member).count() == 0:

    members = [

        Member(
            name="Priya Sharma",
            role="Frontend Developer",
            image="https://i.pravatar.cc/150?img=1",
            available=True
        ),

        Member(
            name="Rahul Kumar",
            role="Backend Developer",
            image="https://i.pravatar.cc/150?img=2",
            available=False
        ),

        Member(
            name="Sneha Patel",
            role="UI Designer",
            image="https://i.pravatar.cc/150?img=3",
            available=True
        ),

        Member(
            name="Arjun Reddy",
            role="Python Developer",
            image="https://i.pravatar.cc/150?img=4",
            available=False
        ),

        Member(
            name="Meera Singh",
            role="QA Engineer",
            image="https://i.pravatar.cc/150?img=5",
            available=True
        ),

        Member(
            name="Vikram Rao",
            role="DevOps Engineer",
            image="https://i.pravatar.cc/150?img=6",
            available=True
        )

    ]

    db.add_all(members)

    db.commit()

db.close()


@app.get("/members")
def members():

    db = SessionLocal()

    data = crud.get_members(db)

    db.close()

    return data


@app.post("/toggle/{member_id}")
def toggle(member_id: int):

    db = SessionLocal()

    data = crud.toggle_member(db, member_id)

    db.close()

    return data