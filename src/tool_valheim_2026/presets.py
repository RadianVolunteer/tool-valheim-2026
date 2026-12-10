"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Boss Tracker': 'Boss Tracker for Valheim.',
    'Food Planner': 'Food Planner for Valheim.',
    'Ore Radar': 'Preset Ore Radar on the Valheim page.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# 83rv-cb8e
