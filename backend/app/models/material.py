from sqlalchemy import Column, Integer, String, Text, Table, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base

# Таблица связи материалов с тегами
material_tags = Table(
    'material_tags',
    Base.metadata,
    Column('material_id', Integer, ForeignKey('materials.id'), primary_key=True),
    Column('tag_id', Integer, ForeignKey('tags.id'), primary_key=True)
)

class Tag(Base):
    __tablename__ = "tags"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    category = Column(String)
    
    # Отношения
    materials = relationship("Material", secondary=material_tags, back_populates="tags")
    users = relationship("User", secondary="user_interests", back_populates="interests")

class Material(Base):
    __tablename__ = "materials"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    content_type = Column(String)  # course, article, video
    difficulty_level = Column(String)  # beginner, intermediate, advanced
    duration_minutes = Column(Integer)
    author = Column(String)
    url = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Отношения
    tags = relationship("Tag", secondary=material_tags, back_populates="materials")
    views = relationship("UserMaterialView", back_populates="material")

class UserMaterialView(Base):
    __tablename__ = "user_material_views"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    material_id = Column(Integer, ForeignKey('materials.id'))
    viewed_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Отношения
    user = relationship("User", back_populates="viewed_materials")
    material = relationship("Material", back_populates="views")