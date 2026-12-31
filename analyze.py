from ranges import RANGES


def check(values, gender):
    """Mark every value Low / Normal / High using the normal ranges."""
    rows = []
    for test, value in values.items():
        unit, male, female, crit_low, crit_high = RANGES[test]
        lo, hi = male if gender == "Male" else female
        status = "Low" if value < lo else "High" if value > hi else "Normal"
        critical = (crit_low is not None and value < crit_low) or (crit_high is not None and value > crit_high)
        rows.append({"Test": test, "Value": value, "Unit": unit, "Normal range": f"{lo} - {hi}",
                     "Status": status, "Critical": critical, "lo": lo, "hi": hi})
    return rows


def find_patterns(rows):
    """Look at values together, not one by one. Returns [(name, note)]."""
    s = {r["Test"]: r["Status"] for r in rows}
    low = lambda t: s.get(t) == "Low"
    high = lambda t: s.get(t) == "High"
    found = []

    if low("Hemoglobin") and low("MCV") and (high("RDW") or low("MCH")):
        found.append(("Iron-deficiency pattern",
                      "Low Hb with small red cells and uneven cell size is the classic picture of low iron."))
    elif low("Hemoglobin") and low("MCV"):
        found.append(("Small-cell anemia pattern",
                      "Low Hb with small red cells. Low iron is the most common reason, thalassemia trait is another."))
    elif low("Hemoglobin") and high("MCV"):
        found.append(("Large-cell anemia pattern",
                      "Low Hb with big red cells can point to low vitamin B12 or folate."))
    elif low("Hemoglobin") and s.get("MCV") == "Normal":
        found.append(("Anemia with normal-size cells",
                      "Can come from long illness, blood loss or kidney problems. Your doctor may ask for more tests."))

    if high("WBC") and high("Neutrophils"):
        found.append(("Possible bacterial infection pattern", "High WBC with high neutrophils often goes with an infection."))
    if high("Lymphocytes") and not high("Neutrophils"):
        found.append(("Possible viral pattern", "High lymphocytes often show up during viral infections."))
    if high("Eosinophils"):
        found.append(("Allergy or parasite pattern", "High eosinophils can be due to allergies or worms."))
    if low("Platelets"):
        found.append(("Low platelets", "Can happen with viral infections (dengue is one). Get it rechecked soon."))
    if high("Platelets"):
        found.append(("High platelets", "Often follows infection, inflammation or low iron."))
    if low("WBC") and low("Hemoglobin") and low("Platelets"):
        found.append(("All three cell types are low", "This needs a doctor's attention soon."))
    if high("Hemoglobin") and high("Hematocrit"):
        found.append(("High Hb and Hct", "Dehydration, smoking or living at altitude can do this. Recheck after drinking enough water."))
    return found


def health_score(rows):
    """100 minus points for each abnormal value. Further from normal = more points."""
    score = 100
    for r in rows:
        if r["Status"] == "Normal":
            continue
        edge = r["lo"] if r["Status"] == "Low" else r["hi"]
        gap = abs(r["Value"] - edge) / edge if edge else 0  # how far outside, as a fraction
        score -= 30 if r["Critical"] else 4 + min(16, round(gap * 40))
    return max(score, 0)


def score_label(score):
    if score >= 85:
        return "Looks good", "green"
    if score >= 60:
        return "Needs attention", "orange"
    return "See a doctor soon", "red"
