import os
from dotenv import load_dotenv
from tavily import TavilyClient
load_dotenv()
tv = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
def web_search(query, n=4):
    res = tv.search(query, max_results=n)
    return [{"title": r["title"], "url": r["url"], "content": r["content"]}
            for r in res["results"]]
import ast, operator as op
_OPS = {ast.Add: op.add, ast.Sub: op.sub, ast.Mult: op.mul,
        ast.Div: op.truediv, ast.Pow: op.pow, ast.Mod: op.mod, ast.USub: op.neg}
def _ev(n):
    if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
        return n.value
    if isinstance(n, ast.BinOp) and type(n.op) in _OPS:
        return _OPS[type(n.op)](_ev(n.left), _ev(n.right))
    if isinstance(n, ast.UnaryOp) and type(n.op) in _OPS:
        return _OPS[type(n.op)](_ev(n.operand))
    raise ValueError("unsupported expression")
def calculator(expr):
    return str(_ev(ast.parse(str(expr), mode="eval").body))
