from pydantic import BaseModel

class MemberResponse(BaseModel):

    id: int

    name: str

    role: str

    image: str

    available: bool

    class Config:

        from_attributes = True