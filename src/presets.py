"""Starting-point presets for the in-device menu (values in each control's own units).

Each preset starts from the defaults and overrides a few controls. Route and Bus are
routing setup, not sound, so presets never touch them.
"""
EXCLUDE = ("Route", "Bus")
LEVEL = {"Output": -6}   # high-feedback presets come down 6 dB (see README: Mind the level)
PRESETS = [
    ("Init (defaults)", {}),
    ("Black Ark wash", {"B On": 1, "B Input": 1, "Out Mode": 1, "B Sync": 0, "A Feedback": 0, "B Feedback": 0,
                        "Gen1 Rate": 0.5, "A Depth": 90, "B Depth": 90}),
    ("Stereo swirl (REV)", {"B On": 1, "B Input": 0, "Out Mode": 0, "B Sync": 1, "A Depth": 100, "B Depth": 100,
                            "A Feedback": 75, "B Feedback": 75, "Gen1 Rate": 0.3, **LEVEL}),
    ("Rotating swirl (QUAD)", {"B On": 1, "B Input": 0, "Out Mode": 0, "B Sync": 2, "A Depth": 100, "B Depth": 100,
                               "A Feedback": 60, "B Feedback": 60, "Gen1 Rate": 0.2}),
    ("Skank that reacts (ENV)", {"A Sweep": 2, "Env Amount": 60, "Env Attack": 4, "Env Release": 150,
                                 "A Feedback": 50, "A Depth": 85, "Out Mode": 2}),
    ("Two-speed", {"B On": 1, "B Input": 0, "Out Mode": 0, "B Sweep": 1, "Gen1 Rate": 0.15, "A Depth": 100,
                   "A Feedback": 90, "Gen2 Rate": 4.0, "B Depth": 50, **LEVEL}),
    ("Echo-like square", {"Gen1 Shape": 1, "Gen1 Rate": 2.0, "A Feedback": 85, "A Depth": 100, "Out Mode": 2, **LEVEL}),
    ("Pedal wah (map Pedal)", {"A Sweep": 1, "A Feedback": 90, "A Depth": 100, "Out Mode": 2, **LEVEL}),
    ("Clean modern", {"Character": 1}),
]
