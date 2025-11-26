import operator as op
import regular_expressions as regexp
import re
# prototype of HW implies using integers, but HW should figure out solution for floats
__ops: dict = {
    "+": op.add,
    "-": op.sub,
    "*": op.mul,
    "/": op.itruediv,
    "**": op.pow
}
__exprPattern = re.compile(regexp.arithmeticExpression(__ops))
__operatorPattern = re.compile(regexp.arithmeticOperatorRe(__ops))
__operandPattern = re.compile(r"[\d.]+")


def __binCompute(op1: float, op2: int, operation: float) -> float:
    operator = __ops.get(operation)
    if not operator:
        raise ValueError(f"{operation} not found")
    return operator(op1, op2)


def __ltrEvaluationNoParentheses(expr: str) -> float:
    operands: list[str] = re.split(__operatorPattern, expr)
    operators: list[str] = re.split(__operandPattern, expr)
    res = float(operands[0])
    for i in range(1, len(operands)):
        res = __binCompute(res, float(operands[i]), operators[i])
    return res



    

def __checkArithmeticExpr(expr: str) -> bool:
    if not re.fullmatch(__exprPattern, expr):
        return False
    
    balance = 0
    parentheses_values = {'(': 1, ')': -1}
    for char in expr:
        balance += parentheses_values.get(char, 0)
        if balance < 0:
            return False
            
    return balance == 0

def ltrEvaluation(expr: str) -> float:
    if not __checkArithmeticExpr(expr):
        raise ValueError(f"'syntax error in {expr}' ")
    expr = re.sub(r"\s+", "", expr)
    while mo := re.search(r"\([^()]+\)", expr):
        inner = mo.group()[1:-1]  # removing ()
        value = __ltrEvaluationNoParentheses(inner)
        expr = expr[:mo.start()] + str(value) + expr[mo.end():]
    return __ltrEvaluationNoParentheses(expr)
