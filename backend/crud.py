from sqlalchemy.orm import Session
from models import Member

def get_members(db: Session):

    return db.query(Member).all()


def toggle_member(db: Session, member_id: int):

    member = db.query(Member).filter(Member.id == member_id).first()

    if member:

        member.available = not member.available

        db.commit()

        db.refresh(member)

    return member