"""Measure typing rhythm and correction counts using a visible practice prompt or a synthetic event trace."""

from collections import Counter
from statistics import median


def analyze(events):
    previous = None
    gaps = []
    counts = Counter()
    for event in events:
        moment, kind = event["ms"], event["kind"]
        if type(moment) is not int or moment < 0 or kind not in (
            "letter", "space", "backspace", "other"
        ):
            raise ValueError("Use non-negative ms and a supported category")
        if previous is not None:
            if moment < previous:
                raise ValueError("Event times must be ordered")
            gaps.append(moment - previous)
        counts[kind] += 1
        previous = moment
    return {
        "events": len(events),
        "median_gap_ms": median(gaps) if gaps else 0,
        "corrections": counts["backspace"],
        "categories": [{"kind": k, "count": v} for k, v in counts.items()],
    }


def practice():
    import tkinter as tk
    from time import monotonic

    window = tk.Tk()
    window.title("Typing privacy lab")
    events = []
    start = monotonic()
    label = tk.Label(window, padx=32, pady=30, font=("Arial", 15),
                     text="Type the words 'blue morning' here.\nPress Return to finish.")
    label.pack()

    def observe(event):
        if event.keysym == "Return":
            window.destroy()
            return
        kind = {"space": "space", "BackSpace": "backspace"}.get(event.keysym)
        if kind is None:
            kind = "letter" if event.char.isalpha() else "other"
        events.append({"ms": round((monotonic() - start) * 1000), "kind": kind})
        label.config(text=f"{len(events)} events counted. Press Return to finish.")

    window.bind("<KeyPress>", observe)
    window.mainloop()
    return analyze(events)
