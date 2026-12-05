"""Helpers shared by extraction and the data generators. One definition each."""


def slug(name: str) -> str:
    return "".join(c if c.isalnum() else "_" for c in name.lower()).strip("_")


def cost(units: float, rate: float, rate_type: str) -> float:
    return round(units * rate / (1000 if rate_type == "CPM" else 1), 2)
