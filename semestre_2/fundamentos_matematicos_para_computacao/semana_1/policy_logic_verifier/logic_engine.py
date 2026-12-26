"""Propositional logic, deduction, and finite-domain quantifier engine (UNIVESP COM150)."""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product
import re
from typing import Callable, Mapping, Sequence, TypeVar

T = TypeVar("T")

_TOKEN_RE = re.compile(
    r"\s*(?:(?P<IFF><->)|(?P<IMPLIES>->)|(?P<AND>&)|(?P<OR>\|)|(?P<NOT>[!~])|"
    r"(?P<LPAREN>\()|(?P<RPAREN>\))|(?P<IDENT>[A-Za-z_][A-Za-z0-9_]*))"
)

_KEYWORD_MAP = {
    "NOT": "NOT",
    "AND": "AND",
    "OR": "OR",
    "IMPLIES": "IMPLIES",
    "IFF": "IFF",
}


@dataclass(frozen=True)
class Token:
    kind: str
    value: str
    position: int


@dataclass(frozen=True)
class Var:
    name: str


@dataclass(frozen=True)
class Not:
    operand: "Expr"


@dataclass(frozen=True)
class BinOp:
    op: str
    left: "Expr"
    right: "Expr"


Expr = Var | Not | BinOp


@dataclass(frozen=True)
class TruthTableResult:
    formula: str
    variables: tuple[str, ...]
    row_count: int
    true_count: int
    false_count: int
    classification: str
    rows: tuple[tuple[dict[str, bool], bool], ...]


@dataclass(frozen=True)
class ArgumentResult:
    premises: tuple[str, ...]
    conclusion: str
    variables: tuple[str, ...]
    row_count: int
    valid: bool
    counterexample: dict[str, bool] | None


def tokenize(formula: str) -> list[Token]:
    """Convert a propositional formula string into tokens."""
    if not isinstance(formula, str) or not formula.strip():
        raise ValueError("Formula cannot be empty.")

    tokens: list[Token] = []
    pos = 0
    length = len(formula)
    while pos < length:
        if formula[pos].isspace():
            pos += 1
            continue
        match = _TOKEN_RE.match(formula, pos)
        if not match:
            raise ValueError(f"Unexpected character {formula[pos]!r} at position {pos}.")
        kind = match.lastgroup
        raw = match.group(kind)
        start = match.start(kind)
        if kind == "IDENT":
            upper = raw.upper()
            mapped = _KEYWORD_MAP.get(upper)
            if mapped:
                tokens.append(Token(mapped, raw, start))
            else:
                tokens.append(Token("VAR", raw, start))
        else:
            tokens.append(Token(kind or "", raw, start))
        pos = match.end()

    if not tokens:
        raise ValueError("Formula cannot be empty.")
    return tokens


class _Parser:
    """Recursive-descent parser following Gersting Sec. 1.1 precedence.

    Precedence (highest to lowest): NOT, AND, OR, IMPLIES, IFF.
    """

    def __init__(self, tokens: list[Token]) -> None:
        self._tokens = tokens
        self._index = 0

    def _peek(self) -> Token | None:
        if self._index < len(self._tokens):
            return self._tokens[self._index]
        return None

    def _consume(self, expected: str | None = None) -> Token:
        token = self._peek()
        if token is None:
            raise ValueError("Unexpected end of formula.")
        if expected is not None and token.kind != expected:
            raise ValueError(
                f"Expected {expected}, got {token.kind} ({token.value!r}) at position {token.position}."
            )
        self._index += 1
        return token

    def parse(self) -> Expr:
        expr = self._parse_iff()
        leftover = self._peek()
        if leftover is not None:
            raise ValueError(
                f"Unexpected token {leftover.value!r} at position {leftover.position}."
            )
        return expr

    def _parse_iff(self) -> Expr:
        left = self._parse_implies()
        while (tok := self._peek()) is not None and tok.kind == "IFF":
            self._consume("IFF")
            right = self._parse_implies()
            left = BinOp("IFF", left, right)
        return left

    def _parse_implies(self) -> Expr:
        left = self._parse_or()
        if (tok := self._peek()) is not None and tok.kind == "IMPLIES":
            self._consume("IMPLIES")
            right = self._parse_implies()
            return BinOp("IMPLIES", left, right)
        return left

    def _parse_or(self) -> Expr:
        left = self._parse_and()
        while (tok := self._peek()) is not None and tok.kind == "OR":
            self._consume("OR")
            right = self._parse_and()
            left = BinOp("OR", left, right)
        return left

    def _parse_and(self) -> Expr:
        left = self._parse_not()
        while (tok := self._peek()) is not None and tok.kind == "AND":
            self._consume("AND")
            right = self._parse_not()
            left = BinOp("AND", left, right)
        return left

    def _parse_not(self) -> Expr:
        if (tok := self._peek()) is not None and tok.kind == "NOT":
            self._consume("NOT")
            return Not(self._parse_not())
        return self._parse_atom()

    def _parse_atom(self) -> Expr:
        tok = self._peek()
        if tok is None:
            raise ValueError("Expected variable or '(' before end of formula.")
        if tok.kind == "VAR":
            self._consume("VAR")
            return Var(tok.value)
        if tok.kind == "LPAREN":
            self._consume("LPAREN")
            inner = self._parse_iff()
            self._consume("RPAREN")
            return inner
        raise ValueError(f"Unexpected token {tok.value!r} at position {tok.position}.")


def parse_formula(formula: str) -> Expr:
    """Parse a well-formed propositional formula (fbf) into an AST."""
    return _Parser(tokenize(formula)).parse()


def extract_variables(expr: Expr) -> tuple[str, ...]:
    """Return sorted unique variable names appearing in an expression."""
    found: set[str] = set()

    def _walk(node: Expr) -> None:
        if isinstance(node, Var):
            found.add(node.name)
        elif isinstance(node, Not):
            _walk(node.operand)
        else:
            _walk(node.left)
            _walk(node.right)

    _walk(expr)
    return tuple(sorted(found))


def evaluate(expr: Expr, env: Mapping[str, bool]) -> bool:
    """Evaluate a parsed expression under a boolean valuation."""
    if isinstance(expr, Var):
        if expr.name not in env:
            raise ValueError(f"Missing truth assignment for variable {expr.name!r}.")
        return bool(env[expr.name])
    if isinstance(expr, Not):
        return not evaluate(expr.operand, env)
    left = evaluate(expr.left, env)
    right = evaluate(expr.right, env)
    if expr.op == "AND":
        return left and right
    if expr.op == "OR":
        return left or right
    if expr.op == "IMPLIES":
        return (not left) or right
    if expr.op == "IFF":
        return left == right
    raise ValueError(f"Unsupported operator: {expr.op!r}.")


def truth_table(formula: str) -> TruthTableResult:
    """Build the full 2^n truth table and classify a propositional formula."""
    ast = parse_formula(formula)
    variables = extract_variables(ast)
    rows: list[tuple[dict[str, bool], bool]] = []
    true_count = 0
    for values in product((True, False), repeat=len(variables)):
        env = dict(zip(variables, values))
        result = evaluate(ast, env)
        if result:
            true_count += 1
        rows.append((env, result))
    row_count = len(rows)
    false_count = row_count - true_count
    if true_count == row_count:
        classification = "TAUTOLOGY"
    elif true_count == 0:
        classification = "CONTRADICTION"
    else:
        classification = "CONTINGENT"
    return TruthTableResult(
        formula=formula,
        variables=variables,
        row_count=row_count,
        true_count=true_count,
        false_count=false_count,
        classification=classification,
        rows=tuple(rows),
    )


def are_equivalent(formula_a: str, formula_b: str) -> tuple[bool, dict[str, bool] | None]:
    """Check whether two formulas are logically equivalent (A <-> B is a tautology)."""
    ast_a = parse_formula(formula_a)
    ast_b = parse_formula(formula_b)
    variables = tuple(sorted(set(extract_variables(ast_a)) | set(extract_variables(ast_b))))
    for values in product((True, False), repeat=len(variables)):
        env = dict(zip(variables, values))
        if evaluate(ast_a, env) != evaluate(ast_b, env):
            return False, env
    return True, None


def verify_argument(premises: Sequence[str], conclusion: str) -> ArgumentResult:
    """Check whether (H1 & ... & Hk) -> C is a valid deduction (tautology)."""
    if not premises:
        raise ValueError("At least one premise is required.")
    premise_asts = [parse_formula(p) for p in premises]
    conclusion_ast = parse_formula(conclusion)
    var_set: set[str] = set(extract_variables(conclusion_ast))
    for ast in premise_asts:
        var_set.update(extract_variables(ast))
    variables = tuple(sorted(var_set))
    row_count = 1 << len(variables)
    for values in product((True, False), repeat=len(variables)):
        env = dict(zip(variables, values))
        if all(evaluate(ast, env) for ast in premise_asts) and not evaluate(conclusion_ast, env):
            return ArgumentResult(
                premises=tuple(premises),
                conclusion=conclusion,
                variables=variables,
                row_count=row_count,
                valid=False,
                counterexample=env,
            )
    return ArgumentResult(
        premises=tuple(premises),
        conclusion=conclusion,
        variables=variables,
        row_count=row_count,
        valid=True,
        counterexample=None,
    )


def check_universal(domain: Sequence[T], predicate: Callable[[T], bool]) -> tuple[bool, T | None]:
    """Evaluate universal quantifier (for all x in domain, P(x)) with counterexample."""
    for item in domain:
        if not predicate(item):
            return False, item
    return True, None


def check_existential(domain: Sequence[T], predicate: Callable[[T], bool]) -> tuple[bool, T | None]:
    """Evaluate existential quantifier (exists x in domain, P(x)) with witness."""
    for item in domain:
        if predicate(item):
            return True, item
    return False, None
