from pydantic import BaseModel, Field
from typing import Optional

class CartItemBase(BaseModel):
    product_id: int = Field(...,
                            description="Product ID")
    quantity: int = Field(..., gt=0,
                          description="Quantity (> 0)")


class CartItemCreate(CartItemBase):
    pass


class CartItemUpdate(CartItemBase):
    product_id: int = Field(...,
                            description="Product ID")
    quantity: int = Field(..., gt=0,
                          description="Quantity (> 0)")

class CartItem(BaseModel):
    product_id: int
    name: str = Field(...,
                      description="Product name")
    price: float = Field(..., gt=0,
                         description="Product price")
    quantity: int = Field(..., gt=0,
                          description="Quantity (> 0)")
    subtotal: int = Field(..., gt=0,
                          description="Subtotal (> 0)")
    image_url: Optional[str] = Field(None, description="Product image URL")


class CartResponse(CartItemBase):
    items: list[CartItem] = Field(..., description="List of cart items")
    total: float = Field(..., gt=0, description="Total price")
    items_count: int = Field(..., gt=0, description="Total number of items")

    class Config:
        form_attributes = True
