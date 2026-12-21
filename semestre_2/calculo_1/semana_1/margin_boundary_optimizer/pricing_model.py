"""Mathematical pricing model and domain boundary auditor (UNIVESP MCA501)."""

from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class PointAudit:
    """Domain, constraint, demand, and profit audit for one (x, y) price pair."""

    label: str
    price_gold: float
    price_popular: float
    demand_gold: float
    demand_popular: float
    total_cost: float
    revenue: float
    profit: float
    satisfies_constraint: bool
    non_negative_demand: bool
    feasible: bool
    violation_reason: str


@dataclass(frozen=True)
class PricingModel:
    """Game edition pricing model: L(x, y) = q_g*x + q_p*y - (cost_base - b_g*x - b_p*y)^2."""

    gold_intercept: float = 150.0
    gold_slope: float = 0.5
    popular_intercept: float = 270.0
    popular_slope: float = 1.0
    cost_base: float = 400.0
    price_ratio: float = 2.0  # constraint: x = price_ratio * y

    def __post_init__(self) -> None:
        if self.gold_slope <= 0 or self.popular_slope <= 0:
            raise ValueError("Demand slopes must be positive.")
        if self.price_ratio <= 0:
            raise ValueError("price_ratio must be positive.")

    def gold_price(self, y: float) -> float:
        """Compute constrained Gold price x = price_ratio * y."""
        return self.price_ratio * y

    def gold_demand(self, x: float) -> float:
        """Compute Gold edition demand q_g(x)."""
        return self.gold_intercept - self.gold_slope * x

    def popular_demand(self, y: float) -> float:
        """Compute Popular edition demand q_p(y)."""
        return self.popular_intercept - self.popular_slope * y

    def cost_component(self, x: float, y: float) -> float:
        """Compute quadratic cost term (cost_base - b_g*x - b_p*y)^2."""
        return (self.cost_base - self.gold_slope * x - self.popular_slope * y) ** 2

    def profit(self, x: float, y: float) -> float:
        """Evaluate total profit L(x, y)."""
        q_g = self.gold_demand(x)
        q_p = self.popular_demand(y)
        return q_g * x + q_p * y - self.cost_component(x, y)

    def profit_reduced(self, y: float) -> float:
        """Evaluate reduced single-variable profit L(y) along x = price_ratio * y."""
        return self.profit(self.gold_price(y), y)

    def reduced_quadratic_coeffs(self) -> tuple[float, float, float]:
        """Return exact (a, b, c) for L(y) = a*y^2 + b*y + c under x = price_ratio * y."""
        r = self.price_ratio
        a_g, b_g = self.gold_intercept, self.gold_slope
        a_p, b_p = self.popular_intercept, self.popular_slope
        k = self.cost_base
        m = b_g * r + b_p

        a = -(b_g * (r**2) + b_p + m**2)
        b = a_g * r + a_p + 2.0 * k * m
        c = -(k**2)
        return (a, b, c)

    def valid_y_domain(self) -> tuple[float, float]:
        """Return feasible [y_min, y_max] interval keeping prices and demands non-negative."""
        y_max_gold = self.gold_intercept / (self.gold_slope * self.price_ratio)
        y_max_popular = self.popular_intercept / self.popular_slope
        return (0.0, min(y_max_gold, y_max_popular))

    def unconstrained_vertex(self) -> tuple[float, float]:
        """Return analytical vertex (x*, y*) ignoring non-negative demand boundaries."""
        a, b, _ = self.reduced_quadratic_coeffs()
        y_star = -b / (2.0 * a)
        return (self.gold_price(y_star), y_star)

    def audit_point(self, label: str, x: float, y: float, *, tol: float = 1e-9) -> PointAudit:
        """Audit whether a (x, y) price point satisfies price constraint and domain rules."""
        q_g = self.gold_demand(x)
        q_p = self.popular_demand(y)
        rev = q_g * x + q_p * y
        cost = self.cost_component(x, y)
        prof = rev - cost

        expected_x = self.gold_price(y)
        satisfies_constraint = math.isclose(x, expected_x, rel_tol=0.0, abs_tol=tol)
        non_neg_prices = x >= -tol and y >= -tol
        non_neg_demand = q_g >= -tol and q_p >= -tol

        reasons: list[str] = []
        if not non_neg_prices:
            reasons.append("negative price")
        if not satisfies_constraint:
            reasons.append(f"constraint violated (expected x={expected_x:.2f})")
        if q_g < -tol:
            reasons.append(f"negative Gold demand ({q_g:.2f})")
        if q_p < -tol:
            reasons.append(f"negative Popular demand ({q_p:.2f})")

        feasible = non_neg_prices and satisfies_constraint and non_neg_demand
        reason_text = "OK" if feasible else "; ".join(reasons)

        return PointAudit(
            label=label,
            price_gold=round(x, 6),
            price_popular=round(y, 6),
            demand_gold=round(q_g, 6),
            demand_popular=round(q_p, 6),
            total_cost=round(cost, 6),
            revenue=round(rev, 6),
            profit=round(prof, 6),
            satisfies_constraint=satisfies_constraint,
            non_negative_demand=non_neg_demand,
            feasible=feasible,
            violation_reason=reason_text,
        )
