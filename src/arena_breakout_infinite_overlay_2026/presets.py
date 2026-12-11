"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Aimbot': 'Preset Aimbot on the Arena Breakout Infinite page.',
    'Loot ESP': 'Preset Loot ESP on the Arena Breakout Infinite page.',
    'No Recoil t86': 'No Recoil t86 for Arena Breakout Infinite.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# 6uuk-782c
