from collections.abc import Mapping

def allocate(cents: int, weights: Mapping[str, int]) -> dict[str, int]:
    if type(cents) is not int or any(type(w) is not int or w < 0 for w in weights.values()):
        raise ValueError('use integer cents and nonnegative integer weights')
    total = sum(weights.values())
    if total == 0:
        raise ValueError('total weight must be positive')
    quotas = {name: divmod(abs(cents)*w, total) for name, w in sorted(weights.items())}
    leftover = abs(cents) - sum(floor for floor, _ in quotas.values())
    extra = set(sorted(quotas, key=lambda name: (-quotas[name][1], name))[:leftover])
    sign = -1 if cents < 0 else 1
    return {name: sign*(floor + (name in extra)) for name, (floor, _) in quotas.items()}
