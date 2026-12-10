from fastapi import APIRouter, HTTPException

from app.schemas.calculator import CalculationResponse, Operands
from app.services import calculator

router = APIRouter(prefix="/division", tags=["division"])


def _divide(a: float, b: float) -> CalculationResponse:
    try:
        result = calculator.divide(a, b)
    except ZeroDivisionError as error:
        raise HTTPException(status_code=400, detail=str(error))
    return CalculationResponse(operation="division", a=a, b=b, result=result)


@router.get("", response_model=CalculationResponse)
def division_get(a: float, b: float):
    """GET /division?a=10&b=5"""
    return _divide(a, b)


@router.post("", response_model=CalculationResponse)
def division_post(values: Operands):
    """POST /division with JSON body {"a": 10, "b": 5}"""
    return _divide(values.a, values.b)
