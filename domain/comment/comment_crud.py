from datetime import datetime

from sqlalchemy.orm import Session

from domain.comment.comment_schema import (
    QuestionCommentCreate,
    QuestionCommentUpdate,
)
from models import Question, QuestionComment, User


def create_question_comment(
    db: Session,
    question: Question,
    comment_create: QuestionCommentCreate,
    user: User,
) -> None:
    db_comment = QuestionComment(
        question=question,
        content=comment_create.content,
        create_date=datetime.now(),
        user=user,
    )
    db.add(db_comment)
    db.commit()


def get_question_comment(db: Session, comment_id: int) -> QuestionComment | None:
    return db.query(QuestionComment).get(comment_id)


def update_question_comment(
    db: Session,
    db_comment: QuestionComment,
    comment_update: QuestionCommentUpdate,
) -> None:
    db_comment.content = comment_update.content
    db_comment.modify_date = datetime.now()
    db.add(db_comment)
    db.commit()


def delete_question_comment(db: Session, db_comment: QuestionComment) -> None:
    db.delete(db_comment)
    db.commit()

