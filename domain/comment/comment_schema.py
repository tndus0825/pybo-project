import datetime

from pydantic import BaseModel, field_validator

from domain.user.user_schema import User


class QuestionCommentBase(BaseModel):
    content: str

    @field_validator('content')
    @classmethod
    def not_empty(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError('빈 값은 허용되지 않습니다.')
        return v


class QuestionComment(QuestionCommentBase):
    id: int
    question_id: int
    create_date: datetime.datetime
    modify_date: datetime.datetime | None = None
    user: User | None = None


class QuestionCommentCreate(QuestionCommentBase):
    pass


class QuestionCommentUpdate(QuestionCommentBase):
    comment_id: int


class QuestionCommentDelete(BaseModel):
    comment_id: int

