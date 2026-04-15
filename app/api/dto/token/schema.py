from pydantic import BaseModel


class TokenSchema(BaseModel):
    token: str


class NewToken(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str

    class Config:
        from_attributes = True

