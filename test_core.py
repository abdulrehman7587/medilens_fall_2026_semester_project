from analyze import check, find_patterns, health_score
from extract import parse_values
from privacy import scrub

SAMPLE = open("sample_report.txt").read()


def test_privacy_hides_personal_details():
    clean, hidden = scrub(SAMPLE)
    assert "Ayesha" not in clean and "0300" not in clean and "31101" not in clean
    assert hidden >= 4


def test_parse_finds_all_values_and_fixes_units():
    values = parse_values(scrub(SAMPLE)[0])
    assert len(values) == 14
    assert values["Hemoglobin"] == 9.8
    assert values["WBC"] == 7.2          # 7,200 /cumm -> 7.2
    assert values["Platelets"] == 310.0  # 310,000 /cumm -> 310
    assert values["MCH"] == 24.5         # MCH must not be read as MCHC
    assert values["MCHC"] == 31.0


def test_sample_is_iron_deficiency_pattern():
    rows = check(parse_values(scrub(SAMPLE)[0]), "Female")
    names = [name for name, _ in find_patterns(rows)]
    assert "Iron-deficiency pattern" in names
    assert 0 < health_score(rows) < 85


def test_gender_changes_the_flag():
    assert check({"Hemoglobin": 13.0}, "Male")[0]["Status"] == "Low"
    assert check({"Hemoglobin": 13.0}, "Female")[0]["Status"] == "Normal"


def test_critical_value_and_perfect_score():
    assert check({"Hemoglobin": 6.0}, "Male")[0]["Critical"]
    assert health_score(check({"Hemoglobin": 15.0, "MCV": 90}, "Male")) == 100


def test_diet_iron_and_shorten():
    import diet, ai_doctor
    rows = check({"Hemoglobin": 9.8, "MCV": 72, "Platelets": 100}, "Male")
    titles = [c["title"] for c in diet.plan(rows)]
    assert "Build up your iron" in titles and any("platelets" in t.lower() for t in titles)
    long = "\n".join(f"- bullet number {i} has some words in it here" for i in range(60))
    assert len(ai_doctor.shorten(long).split()) <= 110
