from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[float]=None
    stock_quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadProducts(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[float]=None
    stock_quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    total_amount: Optional[float]=None
    payment_method: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTransactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    total_amount: Optional[float]=None
    payment_method: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    transaction_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    unit_price: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadOrderItems(BaseModel):
    transaction_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    unit_price: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ActivityBookings(BaseModel):
    order_item_id: Optional[Union[int, float]]=None
    guest_name: Optional[str]=None
    scheduled_dt: Optional[Any]=None
    booking_status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadActivityBookings(BaseModel):
    order_item_id: Optional[Union[int, float]]=None
    guest_name: Optional[str]=None
    scheduled_dt: Optional[Any]=None
    booking_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTransactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    total_amount: Optional[Any]=None
    payment_method: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    total_amount: Optional[Any]=None
    payment_method: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    transaction_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    unit_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrderItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    transaction_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    unit_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[Any]=None
    stock_quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[Any]=None
    stock_quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostActivityBookings(BaseModel):
    order_item_id: Optional[Union[int, float]]=None
    guest_name: Optional[str]=None
    scheduled_dt: Optional[str]=None
    booking_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivityBookingsId(BaseModel):
    id: Union[int, float] = Field(...)
    order_item_id: Optional[Union[int, float]]=None
    guest_name: Optional[str]=None
    scheduled_dt: Optional[str]=None
    booking_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetActivityBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_activity_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteActivityBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_activity_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
