from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Coupons(BaseModel):
    code: Optional[str]=None
    description: Optional[str]=None
    discount_type: Optional[str]=None
    discount_value: Optional[str]=None
    max_usage: Optional[str]=None
    used_count: Optional[str]=None
    start_date: Optional[str]=None
    expiry_date: Optional[str]=None
    is_active: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None


class ReadCoupons(BaseModel):
    code: Optional[str]=None
    description: Optional[str]=None
    discount_type: Optional[str]=None
    discount_value: Optional[str]=None
    max_usage: Optional[str]=None
    used_count: Optional[str]=None
    start_date: Optional[str]=None
    expiry_date: Optional[str]=None
    is_active: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingRecords(BaseModel):
    vehicle_id: Optional[Union[int, float]]=None
    slot_id: Optional[Union[int, float]]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    total_duration: Optional[str]=None
    charges: Optional[str]=None
    payment_status: Optional[str]=None
    created_at: Optional[str]=None


class ReadParkingRecords(BaseModel):
    vehicle_id: Optional[Union[int, float]]=None
    slot_id: Optional[Union[int, float]]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    total_duration: Optional[str]=None
    charges: Optional[str]=None
    payment_status: Optional[str]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    vehicle_number: Optional[str]=None
    vehicle_type: Optional[str]=None
    owner_name: Optional[str]=None
    contact_number: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None


class ReadVehicles(BaseModel):
    vehicle_number: Optional[str]=None
    vehicle_type: Optional[str]=None
    owner_name: Optional[str]=None
    contact_number: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingSlots(BaseModel):
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    is_occupied: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None


class ReadParkingSlots(BaseModel):
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    is_occupied: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    record_id: Optional[Union[int, float]]=None
    payment_mode: Optional[str]=None
    amount: Optional[str]=None
    payment_status: Optional[str]=None
    transaction_date: Optional[str]=None


class ReadPayments(BaseModel):
    record_id: Optional[Union[int, float]]=None
    payment_mode: Optional[str]=None
    amount: Optional[str]=None
    payment_status: Optional[str]=None
    transaction_date: Optional[str]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    payment_id: Optional[Union[int, float]]=None
    coupon_id: Optional[Union[int, float]]=None
    original_amount: Optional[str]=None
    discount_amount: Optional[str]=None
    final_amount: Optional[str]=None
    transaction_time: Optional[str]=None


class ReadTransactions(BaseModel):
    payment_id: Optional[Union[int, float]]=None
    coupon_id: Optional[Union[int, float]]=None
    original_amount: Optional[str]=None
    discount_amount: Optional[str]=None
    final_amount: Optional[str]=None
    transaction_time: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[str]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[str]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


