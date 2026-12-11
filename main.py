import ast
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sympy as sp
from sympy.parsing.latex import parse_latex

app = FastAPI()

# Allow your frontend webpage to communicate with this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def parse_math(latex_str: str):
    # Clean MathLive-specific LaTeX wrappers like \left( and \right)
    cleaned = (
        latex_str.replace(r"\left(", "(")
        .replace(r"\right)", ")")
        .replace(r"\left[", "[")
        .replace(r"\right]", "]")
    )
    return parse_latex(cleaned)

class MathRequest(BaseModel):
    operation: str      # "diff", "integrate", "solve", "limit", or "rank"
    expression: str
    variable: str = "x"
    point: str = "0"

@app.post("/api/calculate")
def calculate(req: MathRequest):
    try:
        x = sp.Symbol(req.variable)

        if req.operation == "diff":
            expr = parse_math(req.expression)
            res = sp.diff(expr, x)

        elif req.operation == "integrate":
            expr = parse_math(req.expression)
            res = sp.integrate(expr, x)

        elif req.operation == "solve":
            if "=" in req.expression:
                lhs, rhs = req.expression.split("=", 1)
                eq = sp.Eq(parse_math(lhs), parse_math(rhs))
            else:
                eq = sp.Eq(parse_math(req.expression), 0)
            res = sp.solve(eq, x)

        elif req.operation == "limit":
            expr = parse_math(req.expression)
            pt = sp.oo if req.point.strip() in ("oo", "inf", "∞", r"\infty") else parse_math(req.point)
            res = sp.limit(expr, x, pt)

        elif req.operation == "rank":
            matrix_data = ast.literal_eval(req.expression)
            res = sp.Matrix(matrix_data).rank()
            return {"result": str(res), "latex": str(res)}

        else:
            raise HTTPException(status_code=400, detail="Unsupported operation")

        return {
            "result": str(res),
            "latex": sp.latex(res),
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid math input: {str(e)}")