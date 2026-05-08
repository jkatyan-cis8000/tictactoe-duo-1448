# Utils layer - pure helper functions

def parse_coordinate(value: str) -> int | None:
    """Parse a string into a valid coordinate (0-2).
    
    Returns None if parsing fails or value is out of range.
    """
    try:
        coord = int(value.strip())
        if 0 <= coord <= 2:
            return coord
        return None
    except (ValueError, AttributeError):
        return None


def is_valid_coordinate(value: str) -> bool:
    """Check if value can be parsed as a valid coordinate."""
    return parse_coordinate(value) is not None
