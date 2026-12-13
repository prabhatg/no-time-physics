"""Only locally available late energy-setting bit and orientation."""
def predict(high,mirror):
    # report the physical exit, with left coded 0
    return int(not high)^mirror
def store(latch,port):
    return port if latch is None else latch
