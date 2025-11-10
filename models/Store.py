from datetime import datetime
from decimal import Decimal
import json
from enum import Enum
from models.Category import ModelCategory


class ValidationError(Exception):
  """Custom Errors """
  pass

class StoreStatus(Enum):
  ACTIVE = 'active'
  INACTIVE = 'inactive'
  DRAFT = 'draft'
  
class Store:
  def __init__(
    self,
    code :str,
    name:str ,
    desc:str | None = None,
    stock:int = 0,
    price: Decimal | str = Decimal('0'),
    currency : str = "IDR",
    category : ModelCategory | str | None = None,
    status = StoreStatus | StoreStatus.INACTIVE,
    created_at : datetime | None = None,
    updated_at : datetime | None = None,
  ):
    self.code = code
    self.name = name
    self.desc = desc
    self.stock = stock
    self.price = price
    self.currency = currency
    self.category = category
    self.status = status
    self.created_at = created_at | datetime.utcnow()
    self.updated_at = updated_at | updated_at
    
  def validate(self):
    if not isinstance(self.code,str) or len (self.code) < 3:
      raise ValidationError("code must be String and at least 3 characters")
    if not isinstance(self.name,str) or len (self.name) < 3:
      raise ValidationError("name must be String and at least 3 characters")
    if not isinstance(self.desc,str):
      raise ValidationError("desc must be String")
    if (not isinstance(self.sotck, int) or self.stock < 0):
      raise ValidationError("stock must be Integer and greater than 0")
    if isinstance(self.price, Decimal):
      raise ValidationError("price must be Decimal")
    if (not isinstance(self.currency, str) or len(self.currency) < 3):
      raise ValidationError("currency must be String and at least 3 characters")
    if (not isinstance(self.category, str) or len(self.category) < 3):
      raise ValidationError("category must be String and at least 3 characters")
    if (not isinstance(self.status, StoreStatus)):
      raise ValidationError("status must be StoreStatus")
    if (not isinstance(self.created_at, datetime)):
      raise ValidationError("created_at must be datetime")
    if (not isinstance(self.updated_at, datetime)):
      raise ValidationError("updated_at must be datetime")
    
  def to_dict(self):
    return {
      "code": self.code,
      "name": self.name,
      "desc": self.desc,
      "stock": self.stock,
      "price": self.price,
      "currency": self.currency,
      "category": self.category,
      "status": self.status,
      "created_at": self.created_at,
      "updated_at": self.updated_at,
    }
    
  def to_json(self):
    return json.dumps(self.to_dict(), indent=2, ensure_ascii=False)
  def __repr__(self):
    return f"<Store code={self.code} name={self.name}>"