import json, re
from llm import ask
from tools import web_search, calculator
from rag import retrieve
TOOLS = {"web_search": web_search, "rag_retrieve": retrieve, "calculator": calculator}
SYSTEM = '''You are a research agent. Pick ONE action per turn.
Actions: web_search (input: query string), rag_retrieve (input: query string), calculator (input: a math expression such as 12*(3+4)), finish.
Reply with JSON only, no markdown fences: {"thought": "...", "action": "...", "input": "..."}'''
def parse_json(text):
    return json.loads(re.search(r"\{.*\}", text, re.S).group())
def run_agent(goal, max_steps=4):
    notes = []
    for i in range(max_steps):
        d = parse_json(ask(
            f"Goal: {goal}\nNotes so far: {json.dumps(notes)[:6000]}\nNext action?", SYSTEM))
        yield {"type": "thought", "step": i + 1, "text": d["thought"], "action": d["action"]}
        if d["action"] == "finish":
            break
        try:
            result = TOOLS[d["action"]](d["input"])
        except Exception as e:
            result = f"Tool error: {e}"
        notes.append({"action": d["action"], "input": d["input"], "result": result})
        yield {"type": "observation", "action": d["action"], "input": d["input"], "result": result}
    answer = ask(f"Goal: {goal}\nEvidence: {json.dumps(notes)[:8000]}\n"
                 "Write a clear, cited answer using only this evidence.")
    verdict = parse_json(ask(
        f"Goal: {goal}\nAnswer: {answer}\nEvidence: {json.dumps(notes)[:6000]}\n"
        'Score 1-10 for accuracy and completeness. JSON only, no markdown fences: {"score": n, "issues": "..."}'))
    yield {"type": "evaluation", "score": verdict["score"], "issues": verdict["issues"]}
    if verdict["score"] < 7:
        answer = ask(f"Improve this answer.\nIssues: {verdict['issues']}\n"
                     f"Answer: {answer}\nEvidence: {json.dumps(notes)[:6000]}")
        yield {"type": "revised"}
    yield {"type": "final", "answer": answer}

