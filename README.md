# Kitchen Plan

A home menu app for Android with two alternating weeks — Week A (Indian) and Week B (international) —
dishes with recipes (Hindi, Hinglish, English),
a shopping list, a calorie/protein tracker and a workout log.

- **Install:** download [`app/KitchenPlan.apk`](app/KitchenPlan.apk) on the phone and open it.
- **Try it in a browser:** open `app/index.html`.

## How updates reach the phone

The app checks [`app/menu.json`](app/menu.json) each time it opens. When that file is newer
than what the phone has, the phone switches to the new menu. No reinstall.

Changing a file in `generator/` starts the **Rebuild menu** action (see the Actions tab),
which regenerates `app/menu.json` and commits it.

## Where things are

| Change | File |
|---|---|
| Week A dishes and recipes, Hinglish + Hindi | `generator/build3.py` |
| Week B dishes, recipes (3 languages), portions | `generator/weekb.py` |
| English recipes, app labels | `generator/app_build.py` |
| Nutrition per 100 g, recipes of simple dishes, daily portions | `generator/foods.py` |
| Exercises and the 6-day split | `generator/workout.py` |
| App screens | `generator/app_template.html` (needs a new APK) |

Printed booklets for the cook: `build3.py` (Week A) and `build_weekb.py` (Week B).

A dish must be changed in all three languages; the build stops if they don't line up,
and phones keep the last good menu.

Food and workout logs stay on the phone. They are never uploaded here.

New APKs are built locally with `android/build.sh`. The signing key is not in this repo.
