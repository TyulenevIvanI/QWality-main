from datetime import datetime

from pydantic import BaseModel


class PermanentlyDeleteCameraInRangeDTO(BaseModel):
    start_date: datetime
    end_date: datetime
