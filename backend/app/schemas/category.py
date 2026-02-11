from pydantic import BaseModel, Field

class CategoryBase(BaseModel):
    name: str = Field(..., min_length=4, max_length=100,
                      description="Category name") # плейсхолдер

    slug: str = Field(..., min_length=4, max_length=100,
                      description="URL-friendly category name") # ... - обязательное поле

class CategoryCreate(CategoryBase):
    pass

class CategoryResponse(CategoryBase):
    id: int = Field(...,
                    description="Unique category ID")

    class Config:
        form_attributes = True # схема из модели
