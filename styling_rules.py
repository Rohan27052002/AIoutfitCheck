from typing import Tuple

# Outfit verdict constants
VERDICT_GREAT = "great"
VERDICT_GOOD = "good"
VERDICT_AVERAGE = "average"
VERDICT_BAD = "bad"

# Curated outfit rules: (shirt_color, pant_color) -> (verdict, message)
OUTFIT_RULES: dict[tuple, tuple] = {
    # Great combos
    ("white", "black"): (VERDICT_GREAT, "A classic power combo. Timeless and always sharp."),
    ("black", "white"): (VERDICT_GREAT, "Bold contrast — clean, confident, effortless."),
    ("white", "navy"): (VERDICT_GREAT, "Crisp and polished. Works for any occasion."),
    ("navy", "white"): (VERDICT_GREAT, "Smart, nautical energy. Highly versatile."),
    ("white", "blue"): (VERDICT_GREAT, "Light and fresh. A go-to winning combination."),
    ("blue", "white"): (VERDICT_GREAT, "Classic pairing. Looks great dressed up or casual."),
    ("white", "beige"): (VERDICT_GOOD, "Soft, clean, and sophisticated. Very wearable."),
    ("beige", "white"): (VERDICT_GOOD, "Tone-on-tone neutrals — understated elegance."),
    ("black", "beige"): (VERDICT_GREAT, "Urban chic. High contrast meets warm neutrals."),
    ("beige", "black"): (VERDICT_GREAT, "Earthy top, grounded base — very stylish."),
    ("blue", "beige"): (VERDICT_GREAT, "Smart casual done right. Relaxed yet refined."),
    ("beige", "blue"): (VERDICT_GREAT, "Breezy and approachable. A summer essential."),
    ("navy", "beige"): (VERDICT_GREAT, "Preppy and polished. A refined classic."),
    ("beige", "navy"): (VERDICT_GREAT, "Elegant mix. Works effortlessly from day to evening."),
    ("white", "grey"): (VERDICT_GOOD, "Minimal and modern. Let accessories do the talking."),
    ("grey", "white"): (VERDICT_GOOD, "Cool and composed. A reliable everyday pair."),
    ("black", "grey"): (VERDICT_GOOD, "Tonal and moody. Pairs well with bold accessories."),
    ("grey", "black"): (VERDICT_GOOD, "Dark and grounded. Works with almost anything."),
    ("navy", "grey"): (VERDICT_GOOD, "Muted and professional. Smart casual at its best."),
    ("grey", "navy"): (VERDICT_GOOD, "Cool-toned and understated. A versatile duo."),
    ("white", "brown"): (VERDICT_GOOD, "Earthy contrast — warm and natural."),
    ("brown", "beige"): (VERDICT_GOOD, "Earthy tones complement each other well."),
    ("blue", "grey"): (VERDICT_GOOD, "Relaxed and versatile. Effortlessly casual."),
    ("grey", "blue"): (VERDICT_GOOD, "Cool palette — modern and easygoing."),
    ("black", "navy"): (VERDICT_AVERAGE, "Too close in tone. Add a belt or shoes to differentiate."),
    ("navy", "black"): (VERDICT_AVERAGE, "Similar dark tones can blur. Add contrast with accessories."),

    # Bad combos
    ("red", "red"): (VERDICT_BAD, "Too intense. Break it up with a neutral."),
    ("blue", "blue"): (VERDICT_BAD, "Denim on denim needs careful styling — risky here."),
    ("green", "green"): (VERDICT_BAD, "Too matchy. Add a neutral layer to balance."),
    ("red", "green"): (VERDICT_BAD, "Colour clash — reads as festive, not fashionable."),
    ("green", "red"): (VERDICT_BAD, "Contrasting and clashing. Choose a neutral for one piece."),
    ("orange", "red"): (VERDICT_BAD, "Both warm and vivid — overpowering together."),
    ("red", "orange"): (VERDICT_BAD, "Too loud in combination. Tone one down."),
    ("yellow", "orange"): (VERDICT_BAD, "Both bright and warm — competing for attention."),
    ("purple", "red"): (VERDICT_BAD, "Bold tones that clash. Use a neutral to anchor."),
    ("red", "purple"): (VERDICT_BAD, "These jewel tones fight each other. Pick one statement piece."),
}

# Same-color combos (auto-generated verdict)
SAME_COLOR_MSG = "Wearing the same color head-to-toe can work, but needs intentional styling — vary textures or shades."

def get_outfit_verdict(shirt_color: str, pant_color: str) -> dict:
    """
    Returns verdict and styling message for a shirt + pant combo.
    """
    shirt = shirt_color.lower().strip()
    pant = pant_color.lower().strip()

    # Same color
    if shirt == pant:
        return {
            "verdict": VERDICT_AVERAGE,
            "message": SAME_COLOR_MSG,
            "score": 50
        }

    # Check direct rule
    if (shirt, pant) in OUTFIT_RULES:
        verdict, message = OUTFIT_RULES[(shirt, pant)]
        score = _verdict_to_score(verdict)
        return {"verdict": verdict, "message": message, "score": score}

    # Heuristic fallback
    neutrals = {"white", "black", "grey", "dark grey", "light grey", "beige", "navy", "neutral", "warm neutral", "cool neutral"}
    brights = {"red", "orange", "yellow", "green", "blue", "purple", "pink"}

    shirt_is_neutral = shirt in neutrals
    pant_is_neutral = pant in neutrals

    if shirt_is_neutral and pant_is_neutral:
        return {
            "verdict": VERDICT_GOOD,
            "message": f"{shirt.capitalize()} and {pant} are both neutrals — a safe, wearable combo. Add a coloured accessory for interest.",
            "score": 70
        }
    elif shirt_is_neutral or pant_is_neutral:
        return {
            "verdict": VERDICT_GOOD,
            "message": f"One neutral anchors the look. {shirt.capitalize()} shirt with {pant} pants reads as balanced and intentional.",
            "score": 65
        }
    elif shirt in brights and pant in brights:
        return {
            "verdict": VERDICT_AVERAGE,
            "message": f"Both pieces are bold. {shirt.capitalize()} and {pant} can clash — try swapping one for a neutral.",
            "score": 40
        }
    else:
        return {
            "verdict": VERDICT_AVERAGE,
            "message": f"This is a mixed combination. Experiment with accessories to tie {shirt} and {pant} together.",
            "score": 55
        }


def _verdict_to_score(verdict: str) -> int:
    return {
        VERDICT_GREAT: 92,
        VERDICT_GOOD: 74,
        VERDICT_AVERAGE: 52,
        VERDICT_BAD: 25,
    }.get(verdict, 50)
