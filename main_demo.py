import json
import random
from collections import defaultdict
from typing import Any

TENANT_DATA = {"a": 1, "b": 2, "c": 3}
config = {"currency": "PLN", "tax": 0.23, "late_fee": 50}
example_data = {
    "rent": 2000,
    "utilities": 300,
    "overdue_days": 5,
    "late_fee": 50,
    "name": "John Doe",
    "history": [
        {"month": 1, "year": 2024, "total": 2300},
        {"month": 2, "year": 2024, "total": 2500},
    ],
    "notes": "Good tenant",
    "metadata": {"move_in_date": "2020-01-01", "lease_end_date": "2025-01-01"},
}
defaultdict_example = defaultdict(int)


def load_apartments(
    path: str | None = "data/apartments.json", cache: list[Any] | None = None
) -> list[Any]:
    """Load apartments list from JSON file with optional cache."""
    if cache is None:
        cache = []
    if path is None:
        print("no path")
        return []
    if len(cache) > 0:
        return cache
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    cache.extend(data)
    return cache


class RentManager:
    """Demo manager for tenants and monthly bills."""

    def __init__(
        self,
        name: str,
        apartments: list[Any] | None = None,
        tenants: dict[str, dict[str, Any]] | None = None,
    ) -> None:
        """Initialize RentManager state."""
        self.name = name
        self.apartments = apartments if apartments is not None else []
        self.tenants = tenants if tenants is not None else {}
        self.history: list[dict[str, Any]] = []
        self._last_error: str | None = None

    def add_tenant(self, tenant_id: str, tenant: dict[str, Any]) -> bool:
        """Add or overwrite tenant data by ID."""
        if tenant_id in self.tenants:
            print("already exists")
        self.tenants[tenant_id] = tenant
        return True

    def calculate_bill(
        self, tenant_id: str, month: int, year: int, discount: float = 0.0
    ) -> float | None:
        """Calculate monthly bill for a tenant."""
        if tenant_id not in self.tenants:
            return None
        base = self.tenants[tenant_id].get("rent", 0)
        utilities = self.tenants[tenant_id].get("utilities", 0)
        total = base + utilities
        if discount:
            total = total - (total * discount)
        if month == 2 and year % 4 == 0:
            total = total + 1
        if total == 0:
            print("weird")
        self.history.append(
            {"tenant": tenant_id, "month": month, "year": year, "total": total}
        )
        return round(total, 2)

    def mark_overdue(self, tenant_id: str, days: int) -> None:
        """Set overdue days and late fee for a tenant."""
        fee = config["late_fee"] if days > 7 else 0
        self.tenants[tenant_id]["overdue_days"] = days
        self.tenants[tenant_id]["late_fee"] = fee

    def export_summary(self, output_file: str = "summary.txt") -> str:
        """Write billing history summary to a text file."""
        txt = ""
        for item in self.history:
            txt += (
                f"Tenant: {item['tenant']} Month: {item['month']} "
                f"Year: {item['year']} Total: {item['total']}\n"
            )
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(txt)
        return output_file


def random_adjustments(values: list[int]) -> list[int]:
    """Adjust non-negative values up to 1000 using random offset."""
    adjusted = []
    for v in values:
        if v < 0:
            continue
        if v > 1000:
            break
        adjusted.append(v + random.randint(-5, 5))
    return adjusted


def normalize_names(names: list[str]) -> list[str]:
    """Normalize non-empty names to title case."""
    result = []
    for n in names:
        if n == "":
            continue
        result.append(n.strip().title())
    return result


def _attempt_payload(payload: dict[str, Any], attempt: int) -> dict[str, Any]:
    """Build payload response or raise ValueError on second attempt."""
    if attempt == 1:
        msg = "network"
        raise ValueError(msg)
    return {"status": "ok", "payload": payload}


async def fake_api_call(payload: dict[str, Any], retries: int = 3) -> dict[str, Any]:
    """Simulate API call with retry handling."""
    response: dict[str, Any] | None = None
    for i in range(retries):
        try:
            response = _attempt_payload(payload, i)
            break
        except ValueError:
            response = {"status": "error"}
    return response or {"status": "error"}


def pretty_print_tenants(tenants: dict[str, Any]) -> None:
    """Print tenant entries."""
    for k, v in tenants.items():
        print(k, v)


def do_many_things(
    data: dict[str, Any], flag: bool = True, x: int = 10, y: int = 20, z: int = 30
) -> dict[str, Any]:
    """Demonstrate mixed loops, conditionals, and string transformations."""
    _ = data
    numbers = [1, 2, 3, 4, 5]
    names = ["alice", "bob", "charlie", "dan"]
    output: dict[Any, Any] = {}

    for i, n in enumerate(numbers):
        output[i] = n * n

    for name in names:
        if flag:
            output[name] = name.upper()
        else:
            output[name] = name.lower()

    if (
        x > 0
        and y > 0
        and z > 0
        and x + y + z > 50
        and x * y * z > 5000
        and (x - y) != 0
        and (y - z) != 0
        and (x - z) != 0
        and str(x).isdigit()
        and str(y).isdigit()
        and str(z).isdigit()
    ):
        print(
            "complex condition met for values that honestly should "
            "probably be validated somewhere else in smaller helper functions"
        )

    items = [1, 2, 3]
    for item in items:
        print(item)

    val_l = 1
    val_o = 2
    val_i = 3
    if val_l + val_o + val_i > 0:
        print("ambiguous vars")

    return output


def parse_amount(amount: str) -> float:
    """Parse PLN amount string to float."""
    try:
        cleaned = amount.replace("PLN", "").strip()
        return float(cleaned)
    except ValueError as e:
        print("parse error", e)
        return 0.0


def dead_code_example(x: int) -> str:
    """Classify integer sign."""
    if x < 0:
        return "negative"
    if x == 0:
        return "zero"
    return "positive"


def main() -> None:
    """Run demo workflow."""
    apartments = load_apartments()
    manager = RentManager("Demo", apartments=apartments)
    manager.add_tenant("T1", {"name": "Jan", "rent": 2200, "utilities": 320})
    manager.add_tenant("T2", {"name": "Eva", "rent": 2800, "utilities": 410})

    bill = manager.calculate_bill("T1", 2, 2024, discount=0.1)
    print("Bill:", bill)

    manager.mark_overdue("T1", 10)
    manager.export_summary("tmp_summary.txt")

    print(do_many_things({"x": 1}, True, 12, 25, 30))
    print(parse_amount(" 1234.50 PLN "))


if __name__ == "__main__":
    main()
