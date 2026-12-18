"""Explicit tokenizer and recursive-descent parser for propositional logic (FBF)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Union


@dataclass(frozen=True)
class Token:
    """Lexical token for a propositional logic formula."""

    kind: str
    value: str
    pos: int


@dataclass(frozen=True)
class Var:
    """Atomic propositional variable."""

    name: str


@dataclass(frozen=True)
class Not:
    """Logical negation (!P)."""

    operand: Expr


@dataclass(frozen=True)
class Binary:
    """Binary logical connective (&, |, ->, <->)."""

    op: str
    left: Expr
    right: Expr


Expr = Union[Var, Not, Binary]

_KEYWORD_MAP: dict[str, str] = {
    "NOT": "NOT",
    "AND": "AND",
    "OR": "OR",
    "IMPLIES": "IMPLIES",
    "IFF": "IFF",
}


def tokenize(formula: str) -> list[Token]:
    """Tokenize a propositional formula supporting ASCII, Unicode, and keyword operators."""
    if not formula or not formula.strip():
        raise ValueError("Formula cannot be empty.")

    tokens: list[Token] = []
    idx = 0
    length = len(formula)

    while idx < length:
        ch = formula[idx]
        if ch.isspace():
            idx += 1
            continue

        if formula.startswith("<->", idx):
            tokens.append(Token("IFF", "<->", idx))
            idx += 3
            continue
        if formula.startswith("->", idx):
            tokens.append(Token("IMPLIES", "->", idx))
            idx += 2
            continue
        if formula.startswith("&&", idx):
            tokens.append(Token("AND", "&&", idx))
            idx += 2
            continue
        if formula.startswith("||", idx):
            tokens.append(Token("OR", "||", idx))
            idx += 2
            continue

        if ch == "(":
            tokens.append(Token("LPAREN", "(", idx))
            idx += 1
            continue
        if ch == ")":
            tokens.append(Token("RPAREN", ")", idx))
            idx += 1
            continue
        if ch in ("!", "~", "¬"):
            tokens.append(Token("NOT", ch, idx))
            idx += 1
            continue
        if ch in ("&", "∧"):
            tokens.append(Token("AND", ch, idx))
            idx += 1
            continue
        if ch in ("|", "∨"):
            tokens.append(Token("OR", ch, idx))
            idx += 1
            continue
        if ch == "→":
            tokens.append(Token("IMPLIES", ch, idx))
            idx += 1
            continue
        if ch == "↔":
            tokens.append(Token("IFF", ch, idx))
            idx += 1
            continue

        if ch.isalpha():
            start = idx
            while idx < length and (formula[idx].isalnum() or formula[idx] == "_"):
                idx += 1
            ident = formula[start:idx]
            kw = _KEYWORD_MAP.get(ident.upper())
            if kw:
                tokens.append(Token(kw, ident, start))
            else:
                tokens.append(Token("VAR", ident, start))
            continue

        raise ValueError(f"Unexpected character {ch!r} at position {idx}.")

    if not tokens:
        raise ValueError("Formula contains no valid tokens.")
    return tokens


class _Parser:
    """Recursive-descent parser enforcing Gersting 1.1 precedence: NOT > AND > OR > IMPLIES > IFF."""

    def __init__(self, tokens: list[Token]) -> None:
        self._tokens = tokens
        self._pos = 0

    def _peek(self) -> Token | None:
        if self._pos < len(self._tokens):
            return self._tokens[self._pos]
        return None

    def _consume(self) -> Token:
        tok = self._tokens[self._pos]
        self._pos += 1
        return tok

    def parse(self) -> Expr:
        expr = self._parse_iff()
        extra = self._peek()
        if extra is not None:
            raise ValueError(f"Unexpected token {extra.value!r} at position {extra.pos}.")
        return expr

    def _parse_iff(self) -> Expr:
        left = self._parse_implies()
        while (tok := self._peek()) is not None and tok.kind == "IFF":
            self._consume()
            right = self._parse_implies()
            left = Binary("<->", left, right)
        return left

    def _parse_implies(self) -> Expr:
        left = self._parse_or()
        if (tok := self._peek()) is not None and tok.kind == "IMPLIES":
            self._consume()
            right = self._parse_implies()
            return Binary("->", left, right)
        return left

    def _parse_or(self) -> Expr:
        left = self._parse_and()
        while (tok := self._peek()) is not None and tok.kind == "OR":
            self._consume()
            right = self._parse_and()
            left = Binary("|", left, right)
        return left

    def _parse_and(self) -> Expr:
        left = self._parse_not()
        while (tok := self._peek()) is not None and tok.kind == "AND":
            self._consume()
            right = self._parse_not()
            left = Binary("&", left, right)
        return left

    def _parse_not(self) -> Expr:
        if (tok := self._peek()) is not None and tok.kind == "NOT":
            self._consume()
            return Not(self._parse_not())
        return self._parse_primary()

    def _parse_primary(self) -> Expr:
        tok = self._peek()
        if tok is None:
            raise ValueError("Unexpected end of formula; expected variable or '('.")
        if tok.kind == "VAR":
            self._consume()
            return Var(tok.value)
        if tok.kind == "LPAREN":
            self._consume()
            inner = self._parse_iff()
            closing = self._peek()
            if closing is None or closing.kind != "RPAREN":
                raise ValueError(f"Unclosed '(' starting at position {tok.pos}.")
            self._consume()
            return inner
        raise ValueError(f"Unexpected token {tok.value!r} at position {tok.pos}; expected variable or '('.")


def parse_formula(formula: str) -> Expr:
    """Parse a well-formed propositional formula (FBF) into an AST."""
    return _Parser(tokenize(formula)).parse()


def extract_variables(expr: Expr) -> list[str]:
    """Return sorted unique propositional variable names from an AST."""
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
    return sorted(found)


def evaluate(expr: Expr, valuation: dict[str, bool]) -> bool:
    """Evaluate an AST under a complete boolean valuation."""
    if isinstance(expr, Var):
        if expr.name not in valuation:
            raise KeyError(f"Missing valuation for variable {expr.name!r}.")
        return valuation[expr.name]
    if isinstance(expr, Not):
        return not evaluate(expr.operand, valuation)
    left_val = evaluate(expr.left, valuation)
    right_val = evaluate(expr.right, valuation)
    if expr.op == "&":
        return left_val and right_val
    if expr.op == "|":
        return left_val or right_val
    if expr.op == "->":
        return (not left_val) or right_val
    if expr.op == "<->":
        return left_val == right_val
    raise ValueError(f"Unsupported operator: {expr.op!r}")
