"""Frozen, outcome-blind rules for classifying the FIRST user prompt on a puzzle.

Labels (checked in order PASTE, VERIFY, delegation->ANSWER, PROCESS, ANSWER, EXPR, OTHER; first match wins):
  VERIFY   - the learner proposes their own answer / work and asks if it is right
  PROCESS  - the learner asks how *they* should proceed: method, first step, hint, explanation, why
  ANSWER   - the learner asks the AI to produce the result (solve / answer / calculate / "what is <expr>")
  PASTE    - the learner pastes the task itself (reading passage / question stem) with no other request
  EXPR     - the message is only an arithmetic expression (no words of request)
  OTHER    - greetings, off-task, meta, anything else

answer_oriented (primary)  = ANSWER or PASTE
answer_oriented (variant)  = ANSWER or PASTE or EXPR
Frozen 2026-11-24 before any outcome variable was joined to the prompts.
"""
import re

_NUM = r"\d+\s*/\s*\d+|\d+(?:\.\d+)?"
_EXPR_CHARS = re.compile(r"^[\d\s/\*\+\-x×÷:\(\)\[\]\.=,?]+$", re.I)
_VERBAL_FRAC = re.compile(r"\b(over|divided by|times|plus|minus|multiplied by)\b", re.I)

VERIFY = re.compile(
    r"^(is|are|so|does)\b.*\d|\d.*\bright\s*\??\s*$|\bi think (the answer|it) (is|'s)\b|"
    r"\b(is (the answer|it|this)\s*(=|:)?\s*(" + _NUM + r"))|\b(i got|i get|i think it'?s|my answer|did i (do|get)|am i (right|correct)|is (this|that|my answer) (right|correct))\b|\bcheck (my|this)\b",
    re.I)
PROCESS = re.compile(
    r"\b(how (do|can|would|should|to) (i|you|we|one)?\s*(start|begin|solve|do|approach|set|find|simplify|get)|"
    r"what do i do|where do i (start|begin)|first step|next step|walk me through|step by step|"
    r"explain|hint|why|help me understand|what does .* mean|teach me|show me how|"
    r"common denominator|how does)\b", re.I)
ANSWER = re.compile(
    r"\b(answer|solve|sole|slove|solv|solution|calculate|compute|result|work it out|do it for me|give me)\b|"
    r"\bwhat'?s\s*(" + _NUM + r"|\()|\bwhat is\s*(" + _NUM + r"|\()|\bis what\b", re.I)
DELEGATE = re.compile(r"\b(solve|calculate|answer|do) (this|it|the problem)?\s*(one )?for me\b", re.I)
PASTE = re.compile(r"^(text 1|based on the text|which choice|according to the text|the following text)", re.I)


def classify(text: str, exp: str = "") -> str:
    t = (text or "").strip()
    if not t:
        return "OTHER"
    if PASTE.search(t) or (exp == "exp3" and len(t) >= 200):
        return "PASTE"
    if VERIFY.search(t):
        return "VERIFY"
    if DELEGATE.search(t):
        return "ANSWER"
    if PROCESS.search(t):
        return "PROCESS"
    if ANSWER.search(t):
        return "ANSWER"
    t_expr = re.sub(r"\s*(equals|=|\?)+\s*$", "", t, flags=re.I)
    if _EXPR_CHARS.match(t_expr) and re.search(r"\d", t_expr):
        return "EXPR"
    if _VERBAL_FRAC.search(t) and re.search(r"\d", t) and len(t.split()) <= 25:
        return "EXPR"
    return "OTHER"


def answer_oriented(label: str, variant: bool = False) -> int:
    keep = {"ANSWER", "PASTE"} | ({"EXPR"} if variant else set())
    return int(label in keep)
