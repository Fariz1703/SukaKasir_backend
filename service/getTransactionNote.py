from sqlalchemy.orm import Session
from collections import defaultdict


from schemas.common.getTransactionNote import GetTransactionNoteResponse,getTransactionItem,GetTransactionNote

from service.transaction import get_transactions
from service.transactionItem import get_transaction_items
from service.product import get_product


from collections import defaultdict

def getTransactionNote(db: Session) -> GetTransactionNoteResponse:
    transaction_payload_data: list[GetTransactionNote] = []
    transactions_payload = get_transactions(db)
    items_payload = get_transaction_items(db)

    items_by_transaction: defaultdict[int, list[getTransactionItem]] = defaultdict(list)
    for item_payload in items_payload:
        items_by_transaction[item_payload.transaction_id].append(
            getTransactionItem(
                product_name=get_product(db, item_payload.product_id).name,
                quantity=item_payload.quantity,
                product_id=item_payload.product_id,
                sell_price=item_payload.unit_price,
            )
        )

    for transaction_payload in transactions_payload:
        item_payload_data = items_by_transaction[transaction_payload.id]

        total_items = sum(item.sell_price * item.quantity for item in item_payload_data)

        transaction_payload_data.append(
            GetTransactionNote(
                id=transaction_payload.id,
                total_Payment=transaction_payload.total_payment,
                change_payment=transaction_payload.total_payment - total_items,
                time_payment=transaction_payload.created_at.time(),
                date_payment=transaction_payload.created_at.date(),
                items=item_payload_data,
            )
        )

    return GetTransactionNoteResponse(response=transaction_payload_data)