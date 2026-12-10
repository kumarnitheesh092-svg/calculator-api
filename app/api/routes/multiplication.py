from fastapi import APIRouter

from app.schemas.calculator import CalculationResponse, Operands
from app.services import calculator

router = APIRouter(prefix="/multiplication", tags=["multiplication"])


@router.get("", response_model=CalculationResponse)
def multiplication_get(a: float, b: float):
    """GET /multiplication?a=10&b=5"""
    return CalculationResponse(operation="multiplication", a=a, b=b, result=calculator.multiply(a, b))


@router.post("", response_model=CalculationResponse)
def multiplication_post(values: Operands):
    """POST /multiplication with JSON body {"a": 10, "b": 5}"""
    return CalculationResponse(
        operation="multiplication", a=values.a, b=values.b, result=calculator.multiply(values.a, values.b)
    )
