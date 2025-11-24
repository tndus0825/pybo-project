from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from starlette import status

from database import get_db
from domain.comment import comment_crud, comment_schema
from domain.question import question_crud
from domain.user.user_router import get_current_user
from models import User

router = APIRouter(
    prefix="/api/comment",
)


@router.post("/question/{question_id}", status_code=status.HTTP_204_NO_CONTENT)
def create_question_comment(
    question_id: int,
    _comment_create: comment_schema.QuestionCommentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    question = question_crud.get_question(db, question_id=question_id)
    if not question:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Question not found")
    comment_crud.create_question_comment(
        db=db,
        question=question,
        comment_create=_comment_create,
        user=current_user,
    )


@router.put("/update", status_code=status.HTTP_204_NO_CONTENT)
def update_question_comment(
    _comment_update: comment_schema.QuestionCommentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    db_comment = comment_crud.get_question_comment(db, comment_id=_comment_update.comment_id)
    if not db_comment:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="데이터를 찾을 수 없습니다.")
    if not db_comment.user or current_user.id != db_comment.user.id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="수정 권한이 없습니다.")
    comment_crud.update_question_comment(db=db, db_comment=db_comment, comment_update=_comment_update)


@router.delete("/delete", status_code=status.HTTP_204_NO_CONTENT)
def delete_question_comment(
    _comment_delete: comment_schema.QuestionCommentDelete,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    db_comment = comment_crud.get_question_comment(db, comment_id=_comment_delete.comment_id)
    if not db_comment:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="데이터를 찾을 수 없습니다.")
    if not db_comment.user or current_user.id != db_comment.user.id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="삭제 권한이 없습니다.")
    comment_crud.delete_question_comment(db=db, db_comment=db_comment)

