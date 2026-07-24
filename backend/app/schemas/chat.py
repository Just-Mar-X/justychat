from pydantic import BaseModel


class ChatCreate(BaseModel):
    user_id: int


class ChatResponse(BaseModel):
    id: int

    model_config = {
        "from_attributes": True
    }