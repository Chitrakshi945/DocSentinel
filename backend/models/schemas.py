from pydantic import BaseModel


class Message(BaseModel):
    text: str

class EchoResponse(BaseModel):
    received: str    