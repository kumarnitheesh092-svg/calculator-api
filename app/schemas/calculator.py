from pydantic import BaseModel


class Operands(BaseModel):
    """Input for POST requests: two numbers."""
    a: float
    b: float


class CalculationResponse(BaseModel):
    """Output of every endpoint."""
    operation: str
    a: float
    b: float
    result: float
