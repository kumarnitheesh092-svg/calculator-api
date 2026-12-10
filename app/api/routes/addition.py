from fastapi import APIRouter

from app.schemas.calculator import CalculationResponse, Operands
from app.services import calculator

router = APIRouter(prefix="/addition", tags=["addition"])


@router.get("", response_model=CalculationResponse)
def addition_get(a: float, b: float):
    """GET /addition?a=10&b=5"""
    return CalculationResponse(operation="addition", a=a, b=b, result=calculator.add(a, b))


@router.post("", response_model=CalculationResponse)
def addition_post(values: Operands):
    """POST /addition with JSON body {"a": 10, "b": 5}"""
    return CalculationResponse(
        operation="addition", a=values.a, b=values.b, result=calculator.add(values.a, values.b)
    )
