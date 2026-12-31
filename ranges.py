# Normal adult ranges: test -> (unit, male range, female range, critical low, critical high)
# Labs differ a little from each other, so treat these as a starting point.
RANGES = {
    "Hemoglobin":  ("g/dL",       (13.5, 17.5), (12.0, 15.5), 7, 20),
    "RBC":         ("million/uL", (4.5, 5.9),   (4.1, 5.1),   None, None),
    "WBC":         ("x10^3/uL",   (4.0, 11.0),  (4.0, 11.0),  2, 30),
    "Platelets":   ("x10^3/uL",   (150, 450),   (150, 450),   50, 1000),
    "Hematocrit":  ("%",          (41, 53),     (36, 46),     None, None),
    "MCV":         ("fL",         (80, 100),    (80, 100),    None, None),
    "MCH":         ("pg",         (27, 33),     (27, 33),     None, None),
    "MCHC":        ("g/dL",       (32, 36),     (32, 36),     None, None),
    "RDW":         ("%",          (11.5, 14.5), (11.5, 14.5), None, None),
    "Neutrophils": ("%",          (40, 70),     (40, 70),     None, None),
    "Lymphocytes": ("%",          (20, 40),     (20, 40),     None, None),
    "Monocytes":   ("%",          (2, 8),       (2, 8),       None, None),
    "Eosinophils": ("%",          (1, 4),       (1, 4),       None, None),
    "Basophils":   ("%",          (0, 1),       (0, 1),       None, None),
}

# the ways each test is usually written at the start of a line in a report (regex)
NAMES = {
    "Hemoglobin":  r"h(?:a)?emoglobin|hb|hgb",
    "RBC":         r"(?:total\s+)?(?:rbc|red\s+blood\s+cells?)(?:\s+count)?",
    "WBC":         r"(?:total\s+)?(?:wbc|white\s+blood\s+cells?|leu[ck]ocytes?|tlc)(?:\s+count)?",
    "Platelets":   r"platelets?(?:\s+count)?|plt",
    "Hematocrit":  r"h(?:a)?ematocrit|hct|pcv|packed\s+cell\s+volume",
    "MCV":         r"mcv",
    "MCH":         r"mch",
    "MCHC":        r"mchc",
    "RDW":         r"rdw(?:[-\s]?cv)?|red\s+cell\s+distribution\s+width",
    "Neutrophils": r"neutrophils?|neut|polymorphs?|polys?",
    "Lymphocytes": r"lymphocytes?|lymphs?",
    "Monocytes":   r"monocytes?|mono",
    "Eosinophils": r"eosinophils?|eos",
    "Basophils":   r"basophils?|baso",
}
