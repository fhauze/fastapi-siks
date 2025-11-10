from datetime import datetime
from decimal import Decimal
from enum import Enum
import json
from typing import Any

class ValidationError(Exception):
    """Custom validation error mirip Pydantic ValidationError."""
    pass


class ModelFactory:
    """
    Base class untuk semua entity model.
    Otomatis validasi saat inisialisasi dan menyediakan to_dict(), to_json(), dll.
    """

    def __init__(self, **kwargs):
        # isi semua atribut dari argumen
        for key, value in kwargs.items():
            setattr(self, key, value)

        # panggil validasi setelah semua field terisi
        self._auto_cast_types()
        self.validate()  # otomatis panggil validasi child class

    def _auto_cast_types(self):
        """Opsional: konversi tipe sederhana (str → Decimal, str → Enum)."""
        for key, value in self.__dict__.items():
            if isinstance(value, str) and key.endswith("_at"):
                try:
                    setattr(self, key, datetime.fromisoformat(value))
                except Exception:
                    pass
            if isinstance(value, str) and key in ("price", "amount", "total"):
                try:
                    setattr(self, key, Decimal(value))
                except Exception:
                    pass

    def validate(self):
        """Harus di-override oleh subclass."""
        raise NotImplementedError("Model harus implementasi validate() sendiri")

    def to_dict(self) -> dict[str, Any]:
        """Konversi object ke dict dengan konversi tipe aman untuk JSON."""
        result = {}
        for key, value in self.__dict__.items():
            if isinstance(value, Enum):
                result[key] = value.value
            elif isinstance(value, Decimal):
                result[key] = str(value)
            elif isinstance(value, datetime):
                result[key] = value.isoformat()
            else:
                result[key] = value
        return result

    def to_json(self) -> str:
        """Konversi ke JSON string."""
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=2)

    def __repr__(self):
        return f"<{self.__class__.__name__} {self.to_dict()}>"
