from typing import Dict, List


class Recommender:
    """Simple deterministic recommender for jade/stone configurations.

    Inputs:
    - desire: desired fortune/area (e.g., 'career', 'wealth', 'health', 'love')
    - profession: user's profession string

    Output:
    - dict with recommended stones, each containing name, type, rationale
    """

    # base mapping for desires to stones
    DESIRE_MAP: Dict[str, List[Dict[str, str]]] = {
        "wealth": [
            {"name": "Yellow Jade", "type": "jade", "rationale": "associated with prosperity and abundance"},
            {"name": "Pyrite", "type": "metallic stone", "rationale": "attracts wealth energy and boosts confidence"},
        ],
        "career": [
            {"name": "Green Jade", "type": "jade", "rationale": "clarity and long-term growth in career"},
            {"name": "Tiger's Eye", "type": "gem", "rationale": "focus, protection, and decision-making"},
        ],
        "health": [
            {"name": "White Jade", "type": "jade", "rationale": "calming and harmonizing the body"},
            {"name": "Clear Quartz", "type": "crystal", "rationale": "amplifies healing and balances energy"},
        ],
        "love": [
            {"name": "Rose Quartz", "type": "crystal", "rationale": "promotes love, compassion and emotional healing"},
            {"name": "Red Jade", "type": "jade", "rationale": "passion and loyal relationships"},
        ],
        "default": [
            {"name": "Green Jade", "type": "jade", "rationale": "general harmony and balance"},
        ],
    }

    # profession modifiers (add or replace a stone based on profession)
    PROFESSION_MAP: Dict[str, Dict[str, List[Dict[str, str]]]] = {
        "artist": {
            "add": [
                {"name": "Lapis Lazuli", "type": "gem", "rationale": "enhances creativity and intuition"}
            ]
        },
        "developer": {
            "add": [
                {"name": "Hematite", "type": "stone", "rationale": "grounding and mental focus for complex tasks"}
            ]
        },
        "manager": {
            "add": [
                {"name": "Smoky Quartz", "type": "crystal", "rationale": "stability, leadership presence, stress relief"}
            ]
        },
        "teacher": {
            "add": [
                {"name": "Amethyst", "type": "crystal", "rationale": "clarity, patience, and calm communication"}
            ]
        },
    }

    @classmethod
    def recommend(cls, desire: str, profession: str) -> Dict:
        desire_key = desire.strip().lower() if desire else "default"
        profession_key = profession.strip().lower() if profession else ""

        base = cls.DESIRE_MAP.get(desire_key, cls.DESIRE_MAP["default"]).copy()

        # simple rule: if profession is in PROFESSION_MAP, extend with 'add'
        if profession_key in cls.PROFESSION_MAP:
            additions = cls.PROFESSION_MAP[profession_key].get("add", [])
            # avoid duplicates by name
            names = {s["name"] for s in base}
            for a in additions:
                if a["name"] not in names:
                    base.append(a)

        # build response
        return {
            "desire": desire_key,
            "profession": profession_key,
            "recommendations": base,
            "note": "This is a cultural and symbolic recommendation for personal interest and enjoyment; not medical, financial, or professional advice."
        }


def main_example():
    print(Recommender.recommend("wealth", "developer"))


if __name__ == "__main__":
    main_example()
