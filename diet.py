"""Desi diet suggestions. Plain Python rules, no AI needed. Educational only."""

IRON_EAT = ["Kaleji (liver), 1-2 times a week", "Palak, methi, sarson ka saag", "Chana, lobia, daal masoor and mash",
            "Khajoor (dates), gur, anaar, chukandar", "Gosht (beef or mutton), anday"]
VIT_C = ["Lemon on salad or daal", "Orange, malta, amla, guava", "Tomato and green chilli in salan"]
IRON_AVOID = ["Chai or coffee within 1 hour of meals (it blocks iron)", "Doodh or dahi together with iron-rich meals"]


def _status(rows):
    return {r["Test"]: r["Status"] for r in rows}


def plan(rows):
    """Returns a list of {title, why, eat, pair, avoid} cards based on the results."""
    s = _status(rows)
    low = lambda t: s.get(t) == "Low"
    high = lambda t: s.get(t) == "High"
    cards = []

    if low("Hemoglobin") or low("MCV") or low("MCH") or low("MCHC"):
        cards.append({"title": "Build up your iron",
                      "why": "Low hemoglobin or small red cells often come from low iron.",
                      "eat": IRON_EAT, "pair": VIT_C, "avoid": IRON_AVOID})

    if high("MCV") and (low("Hemoglobin") or low("RBC")):
        cards.append({"title": "Vitamin B12 and folate",
                      "why": "Big red cells can mean low B12 or folate.",
                      "eat": ["Anday, doodh, dahi, lassi", "Gosht, machli, kaleji", "Palak and daal (folate)"],
                      "pair": ["Orange or malta as a snack"], "avoid": []})

    if low("Platelets"):
        cards.append({"title": "Low platelets: fluids and rest",
                      "why": "Fluids help while you get a recheck. No food is proven to raise platelets.",
                      "eat": ["Nimbu pani, ORS, coconut water, soup", "Anaar and papita are eaten at home, but proof is weak",
                              "Light food: khichdi, daal chawal, yakhni"],
                      "pair": [], "avoid": ["Painkillers taken without asking a doctor"]})

    if high("WBC") or high("Neutrophils"):
        cards.append({"title": "High WBC: support your body",
                      "why": "Often the body fighting an infection. Rest and fluids help.",
                      "eat": ["Plenty of water, nimbu pani", "Warm daal soup, yakhni, khichdi", "Fruit: kinnow, malta, apple"],
                      "pair": [], "avoid": ["Very oily and street food until you feel better"]})

    if low("WBC"):
        cards.append({"title": "Low WBC: protein and hygiene",
                      "why": "Your body may fight germs less well. Eat well and avoid raw or unclean food.",
                      "eat": ["Anday, daal, chicken, dahi", "Well-cooked food only"],
                      "pair": [], "avoid": ["Raw salads from outside", "Unfiltered water and street food"]})

    if high("Hemoglobin") or high("Hematocrit"):
        cards.append({"title": "High Hb: drink more water",
                      "why": "Thick blood is often due to too little water, smoking or high altitude.",
                      "eat": ["8 to 10 glasses of water a day", "Fruit, cucumber, lassi without sugar"],
                      "pair": [], "avoid": ["Smoking"]})

    if high("Platelets") and not low("Hemoglobin"):
        cards.append({"title": "High platelets",
                      "why": "Often follows infection or inflammation. Recheck in a few weeks.",
                      "eat": ["Balanced home food, enough water"], "pair": [], "avoid": []})

    return cards
