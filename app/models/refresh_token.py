from sqlmodel import Field, SQLModel
from datetime import datetime

class RefreshToken(SQLModel, table=True):
    token: str = Field(primary_key=True)
    user_id: str = Field(foreign_key="user.id")
    revoked_at: datetime | None = Field(default=None)
