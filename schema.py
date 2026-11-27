from typing import Optional
from pydantic import BaseModel, Field


class Extracted(BaseModel):
    customer_name: Optional[str] = None
    business_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    city: Optional[str] = None
    requested_service: Optional[str] = None
    preferred_contact: Optional[str] = None
    urgency: Optional[str] = None
    additional_notes: Optional[str] = None