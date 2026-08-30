# utils/helpers.py — Shared utility functions

def format_currency(amount: float) -> str:
    """Format cost as Indian Rupee string."""
    if amount == 0:
        return "Free"
    return f"₹{int(amount)}"


def stars(rating: float) -> str:
    """Convert numeric rating to star string."""
    full  = int(rating)
    half  = 1 if (rating - full) >= 0.5 else 0
    empty = 5 - full - half
    return "★" * full + "½" * half + "☆" * empty


def truncate(text: str, max_len: int = 80) -> str:
    """Truncate long description strings."""
    return text if len(text) <= max_len else text[:max_len - 3] + "..."
