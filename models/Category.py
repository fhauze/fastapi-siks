from datetime import datetime
from typing import Optional
from models.ModelFactory import ModelFactory

class ModelCategory(ModelFactory):
    def __init__(
        self,
        code: str,
        name: str,
        desc: Optional[str] = None,
        created_at: datetime | None = None,
    ):
        super().__init__(
            code=code,
            name=name,
            desc=desc,
            created_at=created_at or datetime.utcnow(),
        )

    def validate(self):
        if not isinstance(self.code, str) or len(self.code) < 2:
            raise ModelFactory.ValidationError("Category code minimal 2 karakter.")
        if not isinstance(self.name, str) or len(self.name) < 3:
            raise ModelFactory.ValidationError("Category name minimal 3 karakter.")
