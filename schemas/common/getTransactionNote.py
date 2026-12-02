from datetime import datetime, time

from pydantic import BaseModel


class getTransactionItem(BaseModel):
    quantity: int
    supplier_id: int | None = None
    product_id: int | None = None
    product_name: str | None = None
    sell_price: int | None = None

class GetTransactionNote(BaseModel):
    id: int
    total_Payment: int
    change_payment: int
    time_payment: time
    date_payment: datetime
    product_supplier_id: int | None = None
    items:list[getTransactionItem]

class GetTransactionNoteResponse(BaseModel):
    response:list[GetTransactionNote]
