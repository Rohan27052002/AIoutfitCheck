def rgb_to_color_name(r: int, g: int, b: int) -> str:
    """
    Map an RGB value to a simple human-readable color name.
    """
    # Normalize
    total = r + g + b

    # White / near-white
    if r > 200 and g > 200 and b > 200:
        return "white"

    # Black / very dark
    if r < 50 and g < 50 and b < 50:
        return "black"

    # Grey
    if abs(r - g) < 20 and abs(g - b) < 20 and abs(r - b) < 20:
        if total < 300:
            return "dark grey"
        elif total < 500:
            return "grey"
        else:
            return "light grey"

    # Navy / dark blue
    if b > r and b > g and b > 100 and r < 80 and g < 80:
        return "navy"

    # Blue
    if b > r and b > g and b > 100:
        return "blue"

    # Red
    if r > 150 and g < 100 and b < 100:
        return "red"

    # Green
    if g > r and g > b and g > 100:
        return "green"

    # Yellow
    if r > 180 and g > 180 and b < 100:
        return "yellow"

    # Orange
    if r > 180 and g > 80 and g < 160 and b < 80:
        return "orange"

    # Brown
    if r > 100 and g > 60 and b < 60 and r > g:
        return "brown"

    # Beige / cream
    if r > 180 and g > 160 and b > 120 and r > b and g > b:
        return "beige"

    # Pink
    if r > 180 and b > 130 and g < 130:
        return "pink"

    # Purple
    if r > 80 and b > 100 and g < 80:
        return "purple"

    # Fallback
    if r > g and r > b:
        return "warm neutral"
    elif b > r and b > g:
        return "cool neutral"
    else:
        return "neutral"


def get_color_hex(r: int, g: int, b: int) -> str:
    return f"#{r:02x}{g:02x}{b:02x}"
