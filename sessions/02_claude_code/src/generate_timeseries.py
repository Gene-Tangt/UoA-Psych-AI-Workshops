"""Generate continuous EEG and fMRI time series that match the trial file.

Reads ../main/stroop_caffeine_study.csv (run generate_dataset.py first) and writes to ../main:

  eeg_pz_timeseries.csv     one EEG channel (Pz) at 100 Hz, for 10 participants
  fmri_voxel_timeseries.csv one prefrontal voxel, one value per scan (TR = 2 s), for everyone

Both are fictional. Trial onsets come from the trial file's timestamps, so the
signals line up with the conditions and per-trial values there.
"""

from math import gamma
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 7
EEG_HZ = 100
EEG_PARTICIPANTS = [f"P{i:03d}" for i in range(1, 11)]  # 5 caffeine, 5 placebo
TR = 2.0  # seconds per fMRI volume
DATA_DIR = Path(__file__).parent.parent / "main"  # CSVs live in ../main

rng = np.random.default_rng(SEED)


def pink_noise(n):
    """1/f noise, like the background activity in real EEG."""
    spectrum = rng.normal(size=n // 2 + 1) + 1j * rng.normal(size=n // 2 + 1)
    freqs = np.fft.rfftfreq(n)
    freqs[0] = freqs[1]
    x = np.fft.irfft(spectrum / np.sqrt(freqs), n)
    return x / x.std()


def hrf(t):
    """Canonical double-gamma haemodynamic response (peaks ~5 s, dips ~15 s)."""
    g = lambda t, a: t ** (a - 1) * np.exp(-t) / gamma(a)
    h = g(t, 6) - g(t, 16) / 6
    return h / h.max()


def session_events(sess):
    onsets = pd.to_datetime(sess["timestamp"])
    t0 = onsets.iloc[0] - pd.Timedelta(seconds=10)  # 10 s rest before the first trial
    ev = sess.assign(onset_s=(onsets - t0).dt.total_seconds().to_numpy())
    end_s = ev["onset_s"].iloc[-1] + 20  # 20 s rest after the last trial
    return ev, end_s


def make_eeg(sess, ev, end_s):
    n = int(end_s * EEG_HZ)
    t = np.arange(n) / EEG_HZ

    # alpha (10 Hz) amplitude follows each trial's eeg_alpha_power, with slow waxing/waning
    trial_idx = np.clip(np.searchsorted(ev["onset_s"].to_numpy(), t, side="right") - 1, 0, len(ev) - 1)
    alpha_amp = np.sqrt(ev["eeg_alpha_power"].to_numpy()[trial_idx]) * 2.5
    alpha_amp = np.convolve(alpha_amp, np.ones(EEG_HZ) / EEG_HZ, mode="same")  # smooth over 1 s
    waxing = 1 + 0.4 * np.sin(2 * np.pi * 0.3 * t + rng.uniform(0, 6))
    alpha_freq = rng.normal(10, 0.5)
    signal = alpha_amp * waxing * np.sin(2 * np.pi * alpha_freq * t + rng.uniform(0, 6))

    signal += pink_noise(n) * 6  # background activity
    signal += rng.normal(0, 1.5, n)  # sensor noise

    # P300: positive bump ~350 ms after each stimulus, bigger for incongruent trials
    erp_t = np.arange(0, 0.8, 1 / EEG_HZ)
    p300 = np.exp(-((erp_t - 0.35) ** 2) / (2 * 0.08 ** 2))
    for onset, cong in zip(ev["onset_s"], ev["congruency"]):
        i = int(onset * EEG_HZ)
        amp = 9 if cong == "incongruent" else 6
        seg = slice(i, min(i + len(p300), n))
        signal[seg] += amp * p300[: seg.stop - seg.start]

    # mark which trial is on screen (blank during rest and breaks)
    durations = np.r_[np.diff(ev["onset_s"]), 2.5]
    in_trial = (t - ev["onset_s"].to_numpy()[trial_idx]) < np.minimum(durations[trial_idx], 2.8)
    in_trial &= t >= ev["onset_s"].iloc[0]
    trial_col = np.where(in_trial, ev["trial"].to_numpy()[trial_idx], np.nan)

    event = np.full(n, "", dtype=object)
    for onset, cong in zip(ev["onset_s"], ev["congruency"]):
        event[int(onset * EEG_HZ)] = f"stimulus_{cong}"

    return pd.DataFrame(
        {
            "time_s": np.round(t, 2),
            "trial": pd.array(trial_col, dtype="Int64"),
            "event": event,
            "eeg_pz_uv": np.round(signal, 2),
        }
    )


def make_fmri(sess, ev, end_s):
    dt = 0.1
    fine_t = np.arange(0, end_s, dt)
    stim = np.zeros_like(fine_t)
    for onset, act in zip(ev["onset_s"], ev["fmri_prefrontal_activation"]):
        stim[int(onset / dt)] += act
    bold = np.convolve(stim, hrf(np.arange(0, 30, dt)))[: len(fine_t)] * 0.6

    vol_t = np.arange(0, end_s, TR)
    bold_tr = bold[(vol_t / dt).astype(int)]
    n = len(vol_t)
    drift = np.linspace(0, rng.normal(0, 0.4), n) + 0.15 * np.sin(2 * np.pi * vol_t / rng.uniform(80, 140))
    noise = np.zeros(n)
    for i in range(1, n):  # AR(1) noise, as in real fMRI
        noise[i] = 0.4 * noise[i - 1] + rng.normal(0, 0.12)
    pct = bold_tr + drift + noise

    onset_counts = np.histogram(ev["onset_s"], bins=np.r_[vol_t, vol_t[-1] + TR])[0]
    incong_counts = np.histogram(
        ev.loc[ev["congruency"] == "incongruent", "onset_s"], bins=np.r_[vol_t, vol_t[-1] + TR]
    )[0]
    return pd.DataFrame(
        {
            "volume": np.arange(1, n + 1),
            "time_s": vol_t,
            "stimuli_in_volume": onset_counts,
            "incongruent_in_volume": incong_counts,
            "bold_pct_change": np.round(pct, 3),
        }
    )


def main():
    trials = pd.read_csv(DATA_DIR / "stroop_caffeine_study.csv")
    keys = ["participant_id", "group", "session_time"]
    eeg_parts, fmri_parts = [], []
    for (pid, group, stime), sess in trials.groupby(keys, sort=False):
        sess = sess.sort_values("trial")
        ev, end_s = session_events(sess)
        info = {"participant_id": pid, "group": group, "session_time": stime}
        fmri_parts.append(make_fmri(sess, ev, end_s).assign(**info))
        if pid in EEG_PARTICIPANTS:
            eeg_parts.append(make_eeg(sess, ev, end_s).assign(**info))

    for name, parts in [("eeg_pz_timeseries.csv", eeg_parts), ("fmri_voxel_timeseries.csv", fmri_parts)]:
        df = pd.concat(parts, ignore_index=True)
        df = df[keys + [c for c in df.columns if c not in keys]]
        df.to_csv(DATA_DIR / name, index=False)
        print(f"Wrote {name}: {len(df):,} rows x {df.shape[1]} columns")


if __name__ == "__main__":
    main()
