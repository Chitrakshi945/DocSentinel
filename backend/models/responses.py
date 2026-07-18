from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str

class VersionResponse(BaseModel):
    version: str

class EchoResponse(BaseModel):
    received: str    