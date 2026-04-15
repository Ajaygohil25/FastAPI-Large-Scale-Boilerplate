from pydantic import BaseModel


class LikeInputSchema(BaseModel):
    pass


class LikeResponseSchema(BaseModel):
    is_liked: bool
    like_count: int

