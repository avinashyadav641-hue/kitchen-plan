"""Workout data for the app: muscle groups, exercise library, and the default 6-day split (editable in the app)."""

# muscle id -> names (hl, hi, en) and a colour
MUSCLES = {
 "chest":     (("Chest", "छाती", "Chest"), "#DC2626"),
 "back":      (("Back", "पीठ", "Back"), "#2563EB"),
 "shoulders": (("Shoulder", "कंधे", "Shoulders"), "#D97706"),
 "biceps":    (("Biceps", "बाइसेप्स", "Biceps"), "#7C3AED"),
 "triceps":   (("Triceps", "ट्राइसेप्स", "Triceps"), "#DB2777"),
 "legs":      (("Legs", "पैर", "Legs"), "#059669"),
 "abs":       (("Abs", "पेट (ऐब्स)", "Abs"), "#0891B2"),
}

# id, name (gym names are the same in every language), muscle, type: w = weight x reps, bw = bodyweight (+extra kg), t = seconds
EXERCISES = [
 ("bench", "Flat barbell bench press", "chest", "w"), ("incline_db", "Incline dumbbell press", "chest", "w"),
 ("cable_fly", "Cable fly", "chest", "w"), ("chest_dips", "Chest dips", "chest", "bw"), ("flat_db", "Flat dumbbell press", "chest", "w"),
 ("incline_bb", "Incline barbell press", "chest", "w"), ("pec_deck", "Pec deck fly", "chest", "w"), ("pushups", "Push-ups", "chest", "bw"),

 ("lat_pulldown", "Lat pulldown", "back", "w"), ("bb_row", "Barbell row", "back", "w"), ("cable_row", "Seated cable row", "back", "w"),
 ("db_row", "One-arm dumbbell row", "back", "w"), ("pullups", "Pull-ups", "back", "bw"), ("tbar_row", "T-bar row", "back", "w"),
 ("straight_pulldown", "Straight-arm pulldown", "back", "w"), ("deadlift", "Deadlift", "back", "w"),

 ("db_press", "Dumbbell shoulder press", "shoulders", "w"), ("lateral", "Lateral raise", "shoulders", "w"),
 ("rear_fly", "Rear delt fly", "shoulders", "w"), ("face_pull", "Face pull", "shoulders", "w"), ("arnold", "Arnold press", "shoulders", "w"),
 ("ohp", "Barbell overhead press", "shoulders", "w"), ("front_raise", "Front raise", "shoulders", "w"), ("shrugs", "Shrugs", "shoulders", "w"),

 ("bb_curl", "Barbell curl", "biceps", "w"), ("hammer", "Hammer curl", "biceps", "w"), ("incline_curl", "Incline dumbbell curl", "biceps", "w"),
 ("preacher", "Preacher curl", "biceps", "w"), ("db_curl", "Dumbbell curl", "biceps", "w"), ("cable_curl", "Cable curl", "biceps", "w"),

 ("pushdown", "Rope pushdown", "triceps", "w"), ("oh_ext", "Overhead dumbbell extension", "triceps", "w"), ("skull", "Skull crusher", "triceps", "w"),
 ("cgbp", "Close-grip bench press", "triceps", "w"), ("bench_dips", "Bench dips", "triceps", "bw"), ("kickback", "Dumbbell kickback", "triceps", "w"),

 ("squat", "Squat", "legs", "w"), ("leg_press", "Leg press", "legs", "w"), ("rdl", "Romanian deadlift", "legs", "w"),
 ("lunges", "Walking lunges", "legs", "w"), ("leg_curl", "Leg curl", "legs", "w"), ("leg_ext", "Leg extension", "legs", "w"), ("calf", "Calf raise", "legs", "w"),

 ("crunch", "Crunches", "abs", "bw"), ("leg_raise", "Hanging leg raise", "abs", "bw"), ("cable_crunch", "Cable crunch", "abs", "w"), ("plank", "Plank", "abs", "t"),
]

# default split, Monday..Sunday: main muscle (more sets), second muscle, exercise list. Sunday = rest.
ROUTINE = [
 ("chest", "triceps",   ["bench", "incline_db", "cable_fly", "chest_dips", "pushdown", "oh_ext"]),
 ("back", "biceps",     ["lat_pulldown", "bb_row", "cable_row", "db_row", "bb_curl", "hammer"]),
 ("shoulders", "legs",  ["db_press", "lateral", "rear_fly", "face_pull", "leg_press", "leg_curl", "calf"]),
 ("triceps", "chest",   ["cgbp", "skull", "pushdown", "oh_ext", "incline_bb", "pec_deck"]),
 ("biceps", "back",     ["bb_curl", "incline_curl", "preacher", "hammer", "pullups", "cable_row"]),
 ("legs", "shoulders",  ["squat", "rdl", "leg_press", "lunges", "calf", "arnold", "lateral"]),
 (None, None, []),
]

def gym_data():
    L3 = ("hl", "hi", "en")
    return dict(
        muscles={k: dict(zip(L3, names), color=c) for k, (names, c) in MUSCLES.items()},
        ex=[dict(id=i, n=n, m=m, t=t) for i, n, m, t in EXERCISES],
        routine=[dict(p=p, s=s, ex=ex) for p, s, ex in ROUTINE],
    )

if __name__ == "__main__":
    ids = {e[0] for e in EXERCISES}
    for p, s, ex in ROUTINE:
        assert all(e in ids for e in ex), ex
    print(len(EXERCISES), "exercises ok")
