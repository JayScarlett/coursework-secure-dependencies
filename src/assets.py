def normalize_asset_id(value: str) -> str:
    """Return the lowercase identifier used in the device inventory."""
    result = value.strip().lower()
    if not result or not result.isascii() or not result.isalnum():
        raise ValueError("Asset identifiers must contain ASCII letters or digits")
    return result

