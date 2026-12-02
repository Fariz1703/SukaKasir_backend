from fastapi import APIRouter, Depends, status
from core.exception import AppException
from sqlalchemy.orm import Session

from core.exception import AppException
from database.dependency import get_db
from schemas.common.respons import ResponseSchema
from schemas.common.getTransactionNote import (
    GetTransactionNoteResponse,
)
from service.getTransactionNote import (
    getTransactionNote,
)

router = APIRouter(
    prefix="/api/get_note_transactions",
    tags=["get_note_transactions Web"]
)

@router.get(
    "",
    response_model=ResponseSchema[GetTransactionNoteResponse]
)
def get_all(
    db: Session = Depends(get_db)
):
    category = getTransactionNote(db)

    if category is None:
        raise AppException(
            status_code=status.HTTP_404_NOT_FOUND,
            message="Category not found"
        )

    return{
        "success" : True,
        "status_code": status.HTTP_200_OK,
        "message" : "category retrieved succesfully",
        "data" : category
    }
