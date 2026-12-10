"""LAW-0052. Finite packet drives with local phase sensing and optional pickup drag."""
import csv
import math
from collections import deque
from dataclasses import dataclass
from contextlib import ExitStack

TURN = 2400
FUEL = 2600
BATTERY = 20_000
RECORD = "id D R L".split()
TRUTH = "id A B C K work heat load reserve switch reset total".split()
INPUTS = "d linked ta tb tc ea eb ec el lost".split()


@dataclass
class Drive:
    base: int
    remaining: int
    angle: int = 0
    work: int = 0
    heat: int = 0

    def stroke(self, trim=0):
        if self.remaining <= 0:
            raise ValueError("empty magazine")
        advance = self.base + trim
        if not 0 <= advance <= FUEL:
            raise ValueError("invalid work per stroke")
        self.remaining -= 1
        self.angle += advance
        self.work += advance
        self.heat += FUEL - advance

    def finish(self):
        while self.remaining:
            self.stroke()


def contact(a, b, law):
    # Sample both local dials before either stroke. Only orientations are sensed.
    phase = (b.angle % TURN - a.angle % TURN) % TURN
    signal = 24 * math.sin(math.tau * phase / TURN)
    assert abs(signal - math.floor(signal) - 0.5) > 1e-12
    half = round(signal)
    k = 2 * half
    if law == "follow":
        a.stroke()
        b.stroke(-k)
    else:
        a.stroke(half)
        b.stroke(-half)
    return k


def operate(law, p, prompt):
    if law not in ("follow", "share", "drag", "mask") or p["lost"] not in range(4):
        raise ValueError("unknown law or loss flag")
    if min(p["ta"], p["tb"], p["tc"]) < 0 or p["linked"] not in (0, 50, 100):
        raise ValueError("invalid preparation")
    a = Drive(TURN, 100 + p["ta"])
    b = Drive(TURN + p["d"], 100 + p["tb"], 200)
    c = Drive(TURN, 100 + p["tc"])
    pa, pb, pc = (u.angle + u.base * u.remaining for u in (a, b, c))
    fuel = FUEL * (a.remaining + b.remaining + c.remaining)
    nominal_work = pa + pb - 200 + pc
    reserve = BATTERY
    load = 0
    coupons = p["linked"]
    fifo = deque()
    net = 0

    # Both switch operations are paid for, even for a sham or an empty link.
    switch = 1
    while coupons:
        k = contact(a, b, law)
        net += k
        coupons -= 1
        # A separate battery supplies the auxiliary heater. Even negative
        # corrections leave a nonnegative local discharge.
        burn = 100 + (3 * (k // 2) if law == "mask" else 0)
        if not 0 <= burn <= reserve:
            raise ValueError("invalid auxiliary discharge")
        reserve -= burn
        load += burn
        if law in ("drag", "mask"):
            fifo.append(k // 2)
            if len(fifo) > 100:
                raise OverflowError("pickup storage exhausted")
            if prompt:
                c.stroke(fifo.popleft())
    switch += 1

    # There is no return edge from C. A delayed pickup can drain the entire
    # queue after A and B finish. A prompt pickup has already used the trims.
    if prompt:
        assert not fifo
        c.finish()
        b.finish()
        a.finish()
    else:
        a.finish()
        b.finish()
        while fifo:
            c.stroke(fifo.popleft())
        c.finish()

    drives = (a, b, c)
    assert not fifo and all(u.remaining == 0 for u in drives)
    work = sum(u.work for u in drives)
    heat = sum(u.heat for u in drives)
    assert work == a.angle + b.angle - 200 + c.angle
    assert fuel == work + heat
    assert reserve + load == BATTERY

    # Reuse the very same A latch in both differences. A lost copy of R
    # does not refund the reset charge on any of the three local latches.
    latches = [a.angle + p["ea"], b.angle + p["eb"], c.angle + p["ec"]]
    ma, mb, mc = latches
    D = (pb - pa) - (mb - ma)
    R = (ma - mc) - (pa - pc)
    # The external calorimeter combines motor waste and heater discharge.
    # It has no latch or reset charge inside the three-drive boundary.
    L = heat + load - (fuel - nominal_work) - 100 * p["linked"] + p["el"]
    reset = 0
    while latches:
        latches.pop()
        reset += 1
    total = fuel + BATTERY + 5
    assert total == work + heat + load + reserve + switch + reset
    obs = (D, "" if p["lost"] & 1 else R, "" if p["lost"] & 2 else L)
    raw = (a.angle, b.angle, c.angle, net, work, heat, load, reserve,
           switch, reset, total)
    return obs, raw


def main():
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    with ExitStack() as files:
        def output(name, fields):
            stream = files.enter_context(open(name + ".csv", "w", newline=""))
            table = csv.writer(stream, lineterminator="\n")
            table.writerow(fields)
            return table

        cases = csv.DictReader(files.enter_context(open("cases.csv", newline="")))
        records = output("records", RECORD)
        truth = output("truth", TRUTH)
        seen = set()
        for row in cases:
            key = row["id"]
            if not key or key in seen:
                raise ValueError("missing or duplicate case")
            seen.add(key)
            p = {field: int(row[field]) for field in INPUTS}
            obs, raw = operate(row["law"], p, prompt=False)
            assert (obs, raw) == operate(row["law"], p, prompt=True), key
            records.writerow((key, *obs))
            truth.writerow((key, *raw))
        assert seen
        print(len(seen), "balanced preparations. Prompt and delayed schedules agree.")


if __name__ == "__main__":
    main()
