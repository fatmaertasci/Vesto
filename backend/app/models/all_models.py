from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Float, ARRAY
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.session import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    full_name = Column(String, nullable=True)
    
    # Relationships
    clothes = relationship("Cloth", back_populates="owner")
    outfits = relationship("Outfit", back_populates="owner")

class Cloth(Base):
    __tablename__ = "clothes"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    category = Column(String) # Top, Bottom, etc.
    sub_category = Column(String) # Tshirt, Jeans, etc.
    color_hex = Column(String)
    image_url = Column(String)
    
    is_dirty = Column(Boolean, default=False)
    last_worn = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Metadata for style engine
    style_vibe = Column(String, nullable=True) # Minimal, Sporty, etc.
    material = Column(String, nullable=True)
    
    owner = relationship("User", back_populates="clothes")

class Outfit(Base):
    __tablename__ = "outfits"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    items = Column(String) # JSON string of item IDs or Array if Postgres
    score = Column(Float)
    outfit_type = Column(String) # Classic, Trend, Bold
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    owner = relationship("User", back_populates="outfits")
