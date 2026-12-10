from fastapi import APIRouter

from app.schemas.calculator import CalculationResponse, Operands
from app.services import calculator

router = APIRouter(prefix="/subtraction", tags=["subtraction"])


@router.get("", response_model=CalculationResponse)
def subtraction_get(a: float, b: float):
    """GET /subtraction?a=10&b=5"""
    return CalculationResponse(operation="subtraction", a=a, b=b, result=calculator.subtract(a, b))


@router.post("", response_model=CalculationResponse)
def subtraction_post(values: Operands):
    """POST /subtraction with JSON body {"a": 10, "b": 5}"""
    return CalculationResponse(
        operation="subtraction", a=values.a, b=values.b, result=calculator.subtract(values.a, values.b)
    )
