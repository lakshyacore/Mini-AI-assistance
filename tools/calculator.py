import ast
import operator

# Only allow these mathematical operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

def calculate(expression):
    """Safely calculate a mathematical expression."""

    try:
        if not isinstance(expression, str):
            return "Error: Expression must be text."

        if len(expression) > 200:
            return "Error: Expression is too long."

        tree = ast.parse(expression, mode="eval")

        def evaluate(node):
            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            if isinstance(node, ast.Constant):
                if type(node.value) in (int, float):
                    return node.value
                raise ValueError("Only numbers are allowed.")

            if isinstance(node, ast.BinOp):
                operation = OPERATORS.get(type(node.op))

                if operation is None:
                    raise ValueError("Operation not allowed.")

                left = evaluate(node.left)
                right = evaluate(node.right)

                if isinstance(node.op, ast.Pow) and abs(right) > 10:
                    raise ValueError("Exponent is too large.")

                result = operation(left, right)

                if isinstance(result, (int, float)) and abs(result) > 1e100:
                    raise ValueError("Result is too large.")

                return result

            if isinstance(node, ast.UnaryOp):
                operation = OPERATORS.get(type(node.op))

                if operation is None:
                    raise ValueError("Operation not allowed.")

                return operation(evaluate(node.operand))

            raise ValueError("Invalid mathematical expression.")

        return evaluate(tree)

    except ZeroDivisionError:
        return "Error: Cannot divide by zero."
    except (ValueError, SyntaxError, OverflowError, TypeError) as error:
        return f"Error: {error}"
