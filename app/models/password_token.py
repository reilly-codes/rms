from sqlmodel import Field, SQLModel
from datetime import datetime
from uuid import UUID

class PasswordToken(SQLModel, table=True):
    token: str = Field(primary_key=True)
    user_id: str = Field(foreign_key="user.id")
    consumed_at: datetime | None = Field(default=None)
