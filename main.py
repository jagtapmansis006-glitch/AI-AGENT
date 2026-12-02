import sys
from agent import run_agent
goal = " ".join(sys.argv[1:]) or input("Goal: ")
for ev in run_agent(goal):
    if ev["type"] == "thought":
        print(f"\n[Step {ev['step']}] {ev['text']} -> {ev['action']}")
    elif ev["type"] == "observation":
        print(f"  Tool: {ev['action']}('{ev['input']}')")
    elif ev["type"] == "evaluation":
        print(f"\nScore: {ev['score']}/10 | Issues: {ev['issues']}")
    elif ev["type"] == "revised":
        print("(answer revised after evaluation)")
    elif ev["type"] == "final":
        print(f"\nANSWER:\n{ev['answer']}")
