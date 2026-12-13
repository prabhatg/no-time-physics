"""Only public bit at causal write. No scheduler, duration or packet state."""
def forecast(port):
    assert port in ('A','B')
    return port
def first(latch,click):
    return latch if latch is not None else click
