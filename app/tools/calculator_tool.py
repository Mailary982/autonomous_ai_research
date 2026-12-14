import ast
import operator
from collections.abc import Callable

from pydantic import BaseModel

from app.tools.base import ToolContext, ToolPolicyError, execute_tracked_tool

_BIN_OPS: dict[type[ast.operator], Callable[[float, float], float]] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
}

_UNARY_OPS: dict[type[ast.unaryop], Callable[[float], float]] = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _eval_ast(node: ast.AST) -> float:
    if isinstance(node, ast.Expression):
        return _eval_ast(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, int | float):
        return float(node.value)
    if isinstance(node, ast.BinOp) and type(node.op) in _BIN_OPS:
        left = _eval_ast(node.left)
        right = _eval_ast(node.right)
        if isinstance(node.op, ast.Div) and right == 0:
            raise ZeroDivisionError("Division by zero")
        return _BIN_OPS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPS:
        return _UNARY_OPS[type(node.op)](_eval_ast(node.operand))
    raise ToolPolicyError("Unsupported or unsafe expression in calculator")


class CalculationResult(BaseModel):
    expression: str
    value: float


class CalculatorTool:
    name = "calculator"

    def run(self, ctx: ToolContext, expression: str) -> CalculationResult:
        def _exec() -> CalculationResult:
            tree = ast.parse(expression.strip(), mode="eval")
            value = round(_eval_ast(tree), 6)
            return CalculationResult(expression=expression, value=value)

        res: CalculationResult = execute_tracked_tool(
            ctx,
            self.name,
            {"expression": expression},
            _exec,
        )
        return res
