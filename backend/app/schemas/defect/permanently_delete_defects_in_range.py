from datetime import datetime

from pydantic import BaseModel


class PermanentlyDeleteDefectsInRangeDTO(BaseModel):
    start_date: datetime
    end_date: datetime
