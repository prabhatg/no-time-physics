"""Verify the LAW-0029 signed phase forecast for a discrete marker register."""
from math import isclose


def phase(drive, retention, gain):
    register = 0.0
    accumulated = 0.0
    for imbalance in drive:
        register = retention * register + (1 - retention) * imbalance
        accumulated += (1 - gain) * imbalance + gain * register
    return accumulated, register


def forecast(retention, gain, drive, markers):
    a = retention**markers
    return 2 * gain * drive * retention * (1-a)**2 / (1-retention)


def check():
    for retention in (0.1, 0.8, 0.99):
        for gain in (0, 0.16, 1):
            for m in (1, 7, 32):
                drive = [1.0]*m + [-1.0]*m
                first, z_first = phase(drive, retention, gain)
                reverse, z_reverse = phase([-value for value in drive], retention, gain)
                assert isclose(first-reverse, forecast(retention, gain, 1, m), abs_tol=1e-12)
                assert isclose(first, -gain * retention * z_first/(1-retention), abs_tol=1e-12)
                assert isclose(reverse, -gain * retention * z_reverse/(1-retention), abs_tol=1e-12)
                assert isclose(phase(drive + [0]*4096, retention, gain)[0], 0, abs_tol=1e-12)


if __name__ == "__main__":
    check()
    print("27 recurrence, reversal and full-tail cases passed")
    for m in (1, 7, 32):
        print(f"m={m}, contrast/(gain * phase per marker)={forecast(.8, 1, 1, m):.9f}")
