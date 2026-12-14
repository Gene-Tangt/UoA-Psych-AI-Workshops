"""Generate a mock cognitive science dataset (fictional; for dashboard practice).

Study: "Caffeine, Sleep and Attention". Participants do a Stroop colour-word
task in a morning and an evening session, after caffeine or a placebo, while
EEG and fMRI are recorded.

One row per trial (long format). Participant- and session-level variables are
repeated on every row so the file can be explored on its own.

Run:  python generate_dataset.py   (writes ../main/stroop_caffeine_study.csv)
"""

from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 2026
N_PARTICIPANTS = 80
N_BLOCKS = 3
TRIALS_PER_BLOCK = 32

rng = np.random.default_rng(SEED)


def make_participants():
    rows = []
    for i in range(N_PARTICIPANTS):
        rows.append(
            {
                "participant_id": f"P{i + 1:03d}",
                "age": int(np.clip(rng.gamma(4, 2.2) + 17, 18, 65)),
                "gender": rng.choice(
                    ["female", "male", "non-binary", "prefer not to say"],
                    p=[0.55, 0.38, 0.05, 0.02],
                ),
                "handedness": rng.choice(["right", "left", "ambidextrous"], p=[0.87, 0.10, 0.03]),
                "education": rng.choice(
                    ["high school", "undergraduate", "postgraduate", None],
                    p=[0.30, 0.48, 0.17, 0.05],
                ),
                "native_english": bool(rng.random() < 0.72),
                "country": rng.choice(
                    ["New Zealand", "Australia", "China", "India", "UK", "USA", "Other"],
                    p=[0.50, 0.12, 0.12, 0.08, 0.07, 0.06, 0.05],
                ),
                "group": "caffeine" if i % 2 == 0 else "placebo",
                "daily_coffee_cups": int(np.clip(rng.poisson(1.8), 0, 6)),
                "stress_score": int(np.clip(rng.poisson(5), 0, 21)),
                # hidden person-level traits (not exported)
                "_rt_base": rng.normal(560, 60),
                "_acc_base": rng.normal(2.6, 0.6),
                "_hr_base": rng.normal(72, 8),
                "_alpha_base": rng.normal(8, 1.5),
                "_bold_base": rng.normal(0.5, 0.15),
            }
        )
    return pd.DataFrame(rows)


def simulate_session(p, session_time, start_dt):
    caffeine = p["group"] == "caffeine"
    sleep_hours = round(float(np.clip(rng.normal(7.0, 1.2), 3.5, 10)), 1)
    sleep_debt = max(0.0, 7 - sleep_hours)

    rt_session = (
        p["_rt_base"]
        + (p["age"] - 25) * 2.0
        - (30 if caffeine else 0)
        + sleep_debt * 25
        + (20 if session_time == "evening" else 0)
        + p["stress_score"] * 2
    )

    rows = []
    t = start_dt
    hr = p["_hr_base"] + (7 if caffeine else 0)
    trial = 0
    for block in range(1, N_BLOCKS + 1):
        tiredness = int(np.clip(round(
            2 + block * (0.6 if caffeine else 1.2) + sleep_debt * 0.6 + rng.normal(0, 0.8)), 1, 10))
        congruency = np.array(["congruent", "incongruent"] * (TRIALS_PER_BLOCK // 2))
        rng.shuffle(congruency)
        for cong in congruency:
            trial += 1
            incong = cong == "incongruent"

            # reaction time: ex-Gaussian (normal + right-skewed tail), slows with time on task
            mu = rt_session + trial * (0.3 if caffeine else 0.7) + (80 if incong else 0)
            rt = rng.normal(mu, 45) + rng.exponential(90)

            logit = p["_acc_base"] - (1.1 if incong else 0) - sleep_debt * 0.3 + (0.3 if caffeine else 0)
            correct = bool(rng.random() < 1 / (1 + np.exp(-logit)))

            missed = bool(rt > 1800 or rng.random() < 0.01)
            if missed:
                rt_out, correct, confidence = np.nan, False, None
            else:
                rt_out = round(float(max(rt, 200)), 1)
                conf_mu = 5.2 + (0.8 if correct else -1.6) - (rt - 600) / 300
                confidence = int(np.clip(round(rng.normal(conf_mu, 0.9)), 1, 7))

            # heart rate: smooth drift across trials (time series)
            target = p["_hr_base"] + (7 if caffeine else 0) + trial * 0.03
            hr = 0.85 * hr + 0.15 * target + rng.normal(0, 1.2)

            # EEG alpha power: rises as people get tired / drowsy, lower with caffeine
            alpha = p["_alpha_base"] + trial * 0.02 + sleep_debt * 0.5 - (1.0 if caffeine else 0)
            alpha = max(0.5, rng.normal(alpha, 1.0))

            # fMRI: % signal change in prefrontal cortex, higher when the task is harder
            bold = p["_bold_base"] + (0.35 if incong else 0) + (0.1 if caffeine else 0) - trial * 0.001
            bold = rng.normal(bold, 0.15)

            rows.append(
                {
                    "session_time": session_time,
                    "sleep_hours": sleep_hours,
                    "block": block,
                    "tiredness_rating": tiredness,
                    "trial": trial,
                    "timestamp": t.isoformat(timespec="seconds"),
                    "congruency": cong,
                    "correct": correct,
                    "missed_response": missed,
                    "reaction_time_ms": rt_out,
                    "confidence": confidence,
                    "heart_rate_bpm": round(float(hr), 1),
                    "eeg_alpha_power": round(float(alpha), 2),
                    "fmri_prefrontal_activation": round(float(bold), 3),
                }
            )
            # next trial: response (or 2 s timeout) + 500 ms fixation + jitter
            t += timedelta(milliseconds=float((2000 if missed else rt_out) + 500 + rng.uniform(0, 300)))
        t += timedelta(seconds=float(rng.uniform(30, 90)))  # break between blocks
    return rows


def main():
    participants = make_participants()
    all_rows = []
    study_start = datetime(2026, 3, 2)
    for idx, p in participants.iterrows():
        day = study_start + timedelta(days=int(idx // 4 * 2 + rng.integers(0, 2)))
        order = ["morning", "evening"] if rng.random() < 0.5 else ["evening", "morning"]
        for s, session_time in enumerate(order):
            hour = rng.integers(8, 11) if session_time == "morning" else rng.integers(17, 20)
            start = (day + timedelta(days=s * 7)).replace(hour=int(hour), minute=int(rng.integers(0, 60)))
            for r in simulate_session(p, session_time, start):
                all_rows.append({**p.to_dict(), **r})

    df = pd.DataFrame(all_rows)
    df = df.drop(columns=[c for c in df.columns if c.startswith("_")])

    # flag participants with overall accuracy below 75%
    acc = df.groupby("participant_id")["correct"].mean()
    df["excluded"] = df["participant_id"].map(acc < 0.75)

    out = Path(__file__).parent.parent / "main" / "stroop_caffeine_study.csv"
    df.to_csv(out, index=False)
    print(f"Wrote {out.name}: {len(df):,} rows x {df.shape[1]} columns")


if __name__ == "__main__":
    main()
