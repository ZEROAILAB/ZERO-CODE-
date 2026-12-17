from dataclasses import asdict, dataclass
import json


@dataclass
class ProductBrief:
    idea: str
    audience: str
    must_have_features: list[str]
    language: str = "Nepali"


def create_brief(idea: str, audience: str, features: list[str]) -> ProductBrief:
    """Create a small, reviewable product brief from user-provided answers."""
    if not idea.strip():
        raise ValueError("Please describe your product idea.")
    if not audience.strip():
        raise ValueError("Please identify who the product is for.")
    clean_features = [feature.strip() for feature in features if feature.strip()]
    return ProductBrief(idea.strip(), audience.strip(), clean_features)


if __name__ == "__main__":
    brief = create_brief(
        "A website for a neighbourhood grocery shop",
        "Local customers in Kathmandu",
        ["Product catalogue", "Prices", "Order form"],
    )
    print(json.dumps(asdict(brief), indent=2, ensure_ascii=False))
