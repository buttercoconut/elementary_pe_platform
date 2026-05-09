from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base

class Activity(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True)
    description = Column(Text, nullable=True)
    video_url = Column(String(255), nullable=True)
    safety_instructions = Column(Text, nullable=True)

    # Relationship to content if needed
    contents = relationship("Content", back_populates="activity")
