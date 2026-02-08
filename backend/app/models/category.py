from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False, index=True)
    slug = Column(String, unique=True, nullable=False, index=True)

    # Связь категрий с товарами
    products = relationship("Product", back_populates="category")


    # для нормального отображения в админке
    def __repr__(self):
        return f"<Category(id={self.id}, name={self.name}, slug={self.slug})>"

