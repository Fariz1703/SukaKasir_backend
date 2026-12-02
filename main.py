from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy import text
from sqlalchemy.orm import Session

from database.dependency import get_db
from schemas.common.respons import ResponseSchema

from core.exception import AppException
import logging
logger = logging.getLogger(__name__)

#web router
from api.web.category import router as web_category_router
from api.web.unit import router as web_unit_router
from api.web.transactionType import router as web_transaction_type_router
from api.web.product import router as web_product_router
from api.web.transaction import router as web_transaction_router
from api.web.transactionItem import router as web_transaction_item_router
from api.web.productSupplier import router as web_product_supplier_router
from api.web.supplier import router as web_supplier_router
from api.web.createTransaction import router as web_create_transaction_router
from api.web.getTransactionNote import router as web_get_transaction_router

#mobile route
from api.mobile.V1.createTransaction import router as mobile_create_transaction_router
from api.mobile.V1.product import router as mobile_product_router
from api.mobile.V1.category import router as mobile_category_router
from api.mobile.V1.supplier import router as mobile_supplier_router
from api.mobile.V1.unit import router as mobile_unit_router
from api.mobile.V1.transactionType import router as mobile_transactionType_router


app_mobile = FastAPI(
    title="Mobile API",
    docs_url="/docs",
    openapi_url="/mobile/openapi.json",
)
app_web = FastAPI(
    title="Web API",
    docs_url="/docs",
    openapi_url="/web/openapi.json",
)
# menjalankan perintah uvicorn main:app --reload untuk menjalankan server
app_web.include_router(web_category_router)
app_web.include_router(web_unit_router)
app_web.include_router(web_transaction_type_router)
app_web.include_router(web_product_router)
app_web.include_router(web_transaction_router)
app_web.include_router(web_transaction_item_router)
app_web.include_router(web_product_supplier_router)
app_web.include_router(web_supplier_router)
app_web.include_router(web_create_transaction_router)
app_web.include_router(web_get_transaction_router)

#Mobile Route
app_mobile.include_router(mobile_create_transaction_router)
app_mobile.include_router(mobile_product_router)
app_mobile.include_router(mobile_category_router)
app_mobile.include_router(mobile_supplier_router)
app_mobile.include_router(mobile_unit_router)
app_mobile.include_router(mobile_transactionType_router)

app = FastAPI(title="Main API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://suka-kasir-web.vercel.app",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/web", app_web)
app.mount("/mobile", app_mobile)




async def app_exception_handler(
    request: Request,
    exc: AppException,
):
    response = ResponseSchema(
        success=False,
        status_code=exc.status_code,
        message=exc.message,
        data=exc.data,
    )

    return JSONResponse(
        status_code=exc.status_code,
        content=response.model_dump(),
    )


app.exception_handler(AppException)(app_exception_handler)

app_mobile.exception_handler(AppException)(
    app_exception_handler
)

app_web.exception_handler(AppException)(
    app_exception_handler
)

@app.get("/")
def root():
    return {
        "message": "API is running"
    }


@app.get("/test-db")
def test_db(
    db: Session = Depends(get_db),
):
    result = db.execute(text("SELECT 1"))

    return {
        "database": result.scalar()
    }