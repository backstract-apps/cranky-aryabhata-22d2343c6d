from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_transactions(request: Request, db: Session):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res


async def get_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
    }
    return res


async def post_transactions(
    request: Request,
    db: Session,
    raw_data: schemas.PostTransactions,
):
    user_id: Union[int, float] = raw_data.user_id
    total_amount: float = raw_data.total_amount
    payment_method: str = raw_data.payment_method
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "total_amount": total_amount,
        "created_at_dt": created_at_dt,
        "payment_method": payment_method,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    # db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
    }
    return res


async def put_transactions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTransactionsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    total_amount: float = raw_data.total_amount
    payment_method: str = raw_data.payment_method
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "total_amount": total_amount,
            "created_at_dt": created_at_dt,
            "payment_method": payment_method,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()

        # db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def delete_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def get_order_items(request: Request, db: Session):

    query = db.query(models.OrderItems)

    order_items_all = query.all()
    order_items_all = (
        [new_data.to_dict() for new_data in order_items_all]
        if order_items_all
        else order_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_all": order_items_all},
    }
    return res


async def get_order_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    order_items_one = query.first()

    order_items_one = (
        (
            order_items_one.to_dict()
            if hasattr(order_items_one, "to_dict")
            else vars(order_items_one)
        )
        if order_items_one
        else order_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_one": order_items_one},
    }
    return res


async def post_order_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostOrderItems,
):
    transaction_id: Union[int, float] = raw_data.transaction_id
    product_id: Union[int, float] = raw_data.product_id
    quantity: Union[int, float] = raw_data.quantity
    unit_price: float = raw_data.unit_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "quantity": quantity,
        "product_id": product_id,
        "unit_price": unit_price,
        "created_at_dt": created_at_dt,
        "transaction_id": transaction_id,
    }
    new_order_items = models.OrderItems(**record_to_be_added)
    db.add(new_order_items)
    db.commit()
    # db.refresh(new_order_items)
    order_items_inserted_record = new_order_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_inserted_record": order_items_inserted_record},
    }
    return res


async def put_order_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOrderItemsId,
):
    id: Union[int, float] = raw_data.id
    transaction_id: Union[int, float] = raw_data.transaction_id
    product_id: Union[int, float] = raw_data.product_id
    quantity: Union[int, float] = raw_data.quantity
    unit_price: float = raw_data.unit_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))
    order_items_edited_record = query.first()

    if order_items_edited_record:
        for key, value in {
            "id": id,
            "quantity": quantity,
            "product_id": product_id,
            "unit_price": unit_price,
            "created_at_dt": created_at_dt,
            "transaction_id": transaction_id,
        }.items():
            setattr(order_items_edited_record, key, value)

        db.commit()

        # db.refresh(order_items_edited_record)

        order_items_edited_record = (
            order_items_edited_record.to_dict()
            if hasattr(order_items_edited_record, "to_dict")
            else vars(order_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_edited_record": order_items_edited_record},
    }
    return res


async def delete_order_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        order_items_deleted = record_to_delete.to_dict()
    else:
        order_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_deleted": order_items_deleted},
    }
    return res


async def get_products(request: Request, db: Session):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def get_products_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
    }
    return res


async def post_products(
    request: Request,
    db: Session,
    raw_data: schemas.PostProducts,
):
    name: str = raw_data.name
    category: str = raw_data.category
    price: float = raw_data.price
    stock_quantity: Union[int, float] = raw_data.stock_quantity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "price": price,
        "category": category,
        "created_at_dt": created_at_dt,
        "stock_quantity": stock_quantity,
    }
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    # db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def put_products_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    category: str = raw_data.category
    price: float = raw_data.price
    stock_quantity: Union[int, float] = raw_data.stock_quantity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "price": price,
            "category": category,
            "created_at_dt": created_at_dt,
            "stock_quantity": stock_quantity,
        }.items():
            setattr(products_edited_record, key, value)

        db.commit()

        # db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def delete_products_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_activity_bookings(request: Request, db: Session):

    query = db.query(models.ActivityBookings)

    activity_bookings_all = query.all()
    activity_bookings_all = (
        [new_data.to_dict() for new_data in activity_bookings_all]
        if activity_bookings_all
        else activity_bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activity_bookings_all": activity_bookings_all},
    }
    return res


async def get_activity_bookings_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ActivityBookings)
    query = query.filter(and_(models.ActivityBookings.id == id))

    activity_bookings_one = query.first()

    activity_bookings_one = (
        (
            activity_bookings_one.to_dict()
            if hasattr(activity_bookings_one, "to_dict")
            else vars(activity_bookings_one)
        )
        if activity_bookings_one
        else activity_bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activity_bookings_one": activity_bookings_one},
    }
    return res


async def post_activity_bookings(
    request: Request,
    db: Session,
    raw_data: schemas.PostActivityBookings,
):
    order_item_id: Union[int, float] = raw_data.order_item_id
    guest_name: str = raw_data.guest_name
    scheduled_dt: str = convert_to_datetime(raw_data.scheduled_dt)
    booking_status: str = raw_data.booking_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "guest_name": guest_name,
        "scheduled_dt": scheduled_dt,
        "created_at_dt": created_at_dt,
        "order_item_id": order_item_id,
        "booking_status": booking_status,
    }
    new_activity_bookings = models.ActivityBookings(**record_to_be_added)
    db.add(new_activity_bookings)
    db.commit()
    # db.refresh(new_activity_bookings)
    activity_bookings_inserted_record = new_activity_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "activity_bookings_inserted_record": activity_bookings_inserted_record
        },
    }
    return res


async def put_activity_bookings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutActivityBookingsId,
):
    id: Union[int, float] = raw_data.id
    order_item_id: Union[int, float] = raw_data.order_item_id
    guest_name: str = raw_data.guest_name
    scheduled_dt: str = convert_to_datetime(raw_data.scheduled_dt)
    booking_status: str = raw_data.booking_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ActivityBookings)
    query = query.filter(and_(models.ActivityBookings.id == id))
    activity_bookings_edited_record = query.first()

    if activity_bookings_edited_record:
        for key, value in {
            "id": id,
            "guest_name": guest_name,
            "scheduled_dt": scheduled_dt,
            "created_at_dt": created_at_dt,
            "order_item_id": order_item_id,
            "booking_status": booking_status,
        }.items():
            setattr(activity_bookings_edited_record, key, value)

        db.commit()

        # db.refresh(activity_bookings_edited_record)

        activity_bookings_edited_record = (
            activity_bookings_edited_record.to_dict()
            if hasattr(activity_bookings_edited_record, "to_dict")
            else vars(activity_bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activity_bookings_edited_record": activity_bookings_edited_record},
    }
    return res


async def delete_activity_bookings_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ActivityBookings)
    query = query.filter(and_(models.ActivityBookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activity_bookings_deleted = record_to_delete.to_dict()
    else:
        activity_bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activity_bookings_deleted": activity_bookings_deleted},
    }
    return res
