from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, Field


class ExportRequestDTO(BaseModel):
    start_date: datetime = Field(..., description="Начальная дата для выборки данных (ISO format)")
    end_date: datetime = Field(..., description="Конечная дата для выборки данных (ISO format)")
    format: Literal["csv", "pdf"] = Field(..., description="Формат экспорта: 'csv' или 'pdf'")


class LogExportRequestDTO(BaseModel):
    start_date: datetime = Field(..., description="Начальная дата для выборки логов (ISO format)")
    end_date: datetime = Field(..., description="Конечная дата для выборки логов (ISO format)")
    format: Literal["csv", "pdf"] = Field(..., description="Формат экспорта: 'csv' или 'pdf'")
    user_id: Optional[int] = Field(default=None, description="Опциональный ID пользователя для фильтрации логов")


class DeleteLogsRequestDTO(BaseModel):
    start_date: datetime = Field(..., description="Начальная дата для выборки логов (ISO format)")
    end_date: datetime = Field(..., description="Конечная дата для выборки логов (ISO format)")
