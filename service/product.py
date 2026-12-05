from sqlalchemy.orm import Session
from fastapi import status

from core.exception import AppException
from repository import product as product_repository
from repository import unit as unit_repository
from repository import category as category_repository
from models.product import Product
from schemas.common.product import ProductCreate, ProductUpdate,ProductResponse
from core.storage import get_image_url

import logging
logger = logging.getLogger(__name__)

def create_product(
    db: Session,
    product_data: ProductCreate,
    image_key: str
) -> ProductResponse:

    if image_key is not None:    
        product = Product(
            name=product_data.name,
            category_id=product_data.category_id,
            image_key = image_key,
            unit_id=product_data.unit_id,
            sku=product_data.sku,
            unit_size=product_data.unit_size,
            sell_price=product_data.sell_price,
        )
    else:
        product = Product(
            name=product_data.name,
            category_id=product_data.category_id,
            unit_id=product_data.unit_id,
            sku=product_data.sku,
            unit_size=product_data.unit_size,
            sell_price=product_data.sell_price,
        )


    try:
        product_repository.create(db, product)
        db.commit()
        db.refresh(product)

        image_url=get_image_url(product.image_key)

        unit_data=unit_repository.get_unit_by_id(db, product.unit_id)
        category_data=category_repository.get_category_by_id(db, product.category_id)

        product_response = ProductResponse(
            id=product.id,
            name=product.name,
            category_id=product.category_id,
            category_name=category_data.name,
            unit_id=product.unit_id,
            unit_name=unit_data.name,
            sku=product.sku,
            unit_size=product.unit_size,
            sell_price=product.sell_price,
            stock=product.stock,
            created_at=product.created_at,
            updated_at=product.updated_at,
            image_url=image_url,
        )

        return product_response

    except Exception as exc:
        db.rollback()

        logger.exception("Failed to create product")

        raise AppException(
            status_code=500,
            message="Failed to create product"
        ) from exc



def get_product(
    db: Session,
    product_id: int
) -> Product | None:

    product = product_repository.get_product_by_id(db, product_id)

    if product is None:
        raise AppException(
            status_code=status.HTTP_404_NOT_FOUND,
            message="Product not found",
        )


    return product

def get_some_product(
    db: Session,
    product_id: list[int]
) -> list[ProductResponse]:


    Products=product_repository.get_some_products(db, product_id)

    product_data=[]

    for product in Products:
        image_url=get_image_url(product.image_key)

        product_response = ProductResponse(
            id=product.id,
            name=product.name,
            category_id=product.category_id,
            unit_id=product.unit_id,
            sku=product.sku,
            unit_size=product.unit_size,
            sell_price=product.sell_price,
            stock=product.stock,
            created_at=product.created_at,
            updated_at=product.updated_at,
            image_url=image_url,
        )

        product_data.append(product_response)

    return product_data



def get_products(
    db: Session
) -> list[ProductResponse]:

    Products= product_repository.get_products(db)

    product_data=[]

    for product in Products:
        image_url=get_image_url(product.image_key)
        unit = unit_repository.get_unit_by_id(db, product.unit_id)
        category = category_repository.get_category_by_id(db, product.category_id)


        product_response = ProductResponse(
            id=product.id,
            name=product.name,
            category_id=product.category_id,
            category_name=category.name,
            unit_id=product.unit_id,
            unit_name=unit.name,
            sku=product.sku,
            unit_size=product.unit_size,
            sell_price=product.sell_price,
            stock=product.stock,
            created_at=product.created_at,
            updated_at=product.updated_at,
            image_url=image_url,
        )

        product_data.append(product_response)

    return product_data




def update_product(
    db: Session,
    product_id: int,
    product_data: ProductUpdate
) -> ProductResponse | None:

    product = get_product(db, product_id)


    if product is None:
        return None


    if product_data.image_key is not None:
        product.image_key = product_data.image_key
    if product_data.name is not None:
        product.name = product_data.name
    if product_data.category_id is not None:
        product.category_id = product_data.category_id
    if product_data.unit_id is not None:
        product.unit_id = product_data.unit_id
    if product_data.sku is not None:
        product.sku = product_data.sku
    if product_data.stock is not None:
        product.stock = product_data.stock
    if product_data.unit_size is not None:
        product.unit_size = product_data.unit_size
    if product_data.sell_price is not None:
        product.sell_price = product_data.sell_price

    try:
        db.commit()
        db.refresh(product)

        image_url=get_image_url(product.image_key)
        unit = unit_repository.get_unit_by_id(db, product.unit_id)
        category = category_repository.get_category_by_id(db, product.category_id)


        product_response = ProductResponse(
                id=product.id,
                name=product.name,
                category_id=product.category_id,
                category_name=category.name,
                unit_id=product.unit_id,
                unit_name=unit.name,
                sku=product.sku,
                image_key=product.image_key,
                unit_size=product.unit_size,
                sell_price=product.sell_price,
                stock=product.stock,
                created_at=product.created_at,
                updated_at=product.updated_at,
                image_url=image_url,
        )

        return product_response

    except Exception as exc:
        db.rollback()
        raise AppException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            message="Failed to update product",
        ) from exc


def delete_product(
    db: Session,
    product_id: int
) -> Product | None:

    product = get_product(db, product_id)

    if product is None:
        return None

    try:
        product_repository.delete_product(db, product)
        db.commit()
        return product

    except Exception as exc:
        db.rollback()

        logger.exception("Failed to create product")

        raise AppException(
            status_code=500,
            message="Failed to delete product"
        ) from exc