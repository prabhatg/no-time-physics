"""LAW-0050. Run the local packet apparatus on cases.csv in the current directory.

Only records.csv goes to the reader. The two other files are conservation
audits. Neither transport losses nor the hidden store locations are inferred
from the recorded dials.
"""
import csv
from contextlib import ExitStack

CELL = 60_000
COST = {"X": 12, "Y": 20, "H": 15}
CAPACITY = {"material": 1_800, "reader": 300, "remote": 300}
CONTINUOUS = {"steady_X": "X", "steady_Y": "Y", "common_XY": "XY",
              "home_H": "H", "global_XYH": "XYH"}
TRANSIENT = {"return_Y": "material", "reader_Y": "reader", "remote_Y": "remote"}
KINDS = set(CONTINUOUS) | set(TRANSIENT) | {
    "quiet", "late_Y", "retain_Y", "heat_Y", "odd_Y", "turn_Y"}


def gate(kind, line, cell):
    """Choose a local output, a periodic divider and a leading packet quota."""
    if line in CONTINUOUS.get(kind, ""):
        return "material", 200, 0
    if line == "Y":
        if kind in TRANSIENT and cell == 1:
            return TRANSIENT[kind], 200, 0
        if kind == "late_Y" and cell == 2:
            return "material", 100, 0
        if kind == "odd_Y":
            return "material", (600 if cell == 1 else 120), 0
        if kind in ("retain_Y", "heat_Y") and cell == 1:
            return ("heat" if kind == "heat_Y" else "material"), 0, 3
    return None, 0, 0


class Rig:
    def __init__(self, case):
        self.key = case["id"]
        self.kind = case["kind"]
        self.boundary = case["boundary"]
        self.zero = int(case["zero"])
        self.lost = int(case["lost"])
        assert self.kind in KINDS and self.lost in (0, 1)
        assert self.boundary in ("material", "inclusive")
        self.dials = dict.fromkeys(COST, 0)
        self.queue = {site: [] for site in CAPACITY}
        self.storage = dict.fromkeys(CAPACITY, 0)
        self.source = self.work = self.heat = self.reset = 0
        self.reset_supply = 8

    def advance(self, line):
        self.work += COST[line]
        self.dials[line] += 1

    def feed(self, line, cell):
        # A fresh cartridge has its own divider. The counters do not wait
        # for corresponding packets from any other channel.
        site, period, first = gate(self.kind, line, cell)
        charge = CELL
        cost = COST[line]
        offered = 0
        self.source += charge
        while charge:
            assert charge >= cost
            charge -= cost
            offered += 1
            if offered <= first or (period and offered % period == 0):
                if site == "heat":
                    self.heat += cost
                else:
                    self.queue[site].append(line)
                    self.storage[site] += cost
                    assert self.storage[site] <= CAPACITY[site]
            else:
                self.advance(line)
        self.check()

    def release(self):
        # The opening of the second cell returns actual retained packets
        # downstream of the divider, before feeding the fresh cartridges.
        if self.kind in TRANSIENT:
            site = TRANSIENT[self.kind]
            while self.queue[site]:
                line = self.queue[site].pop()
                self.storage[site] -= COST[line]
                self.advance(line)
        self.check()

    def check(self):
        for site, packets in self.queue.items():
            assert sum(COST[line] for line in packets) == self.storage[site]
        assert self.work == sum(n * COST[line] for line, n in self.dials.items())
        assert self.source == self.work + self.heat + sum(self.storage.values())
        assert self.reset_supply + self.reset == 8

    def snapshot(self, stage, ledger):
        y_origin = 3 if self.kind == "turn_Y" else 0
        balance = self.storage["material"] + self.zero
        if self.boundary == "inclusive":
            balance += self.storage["reader"]
        latches = [self.dials["X"], self.dials["Y"] - y_origin,
                   self.dials["H"], balance]
        # Losing the copy does not avoid the reset cost.
        copy = [""] * 4 if stage == "M" and self.lost else latches.copy()
        while latches:
            assert self.reset_supply > 0
            latches.pop()
            self.reset_supply -= 1
            self.reset += 1
        self.check()
        ledger.writerow([self.key, stage, *self.storage.values(), self.heat,
                         self.work, self.reset, self.source + self.reset])
        return copy

    def finish(self, dump):
        self.check()
        before = list(self.storage.values())
        dumped = 0
        for site, packets in self.queue.items():
            while packets:
                cost = COST[packets.pop()]
                dumped += cost
                self.storage[site] -= cost
        assert self.reset_supply == 0 and self.reset == 8
        assert self.source == 2 * len(COST) * CELL
        assert not any(self.storage.values()) and dumped == sum(before)
        assert self.source + 8 == self.work + self.heat + self.reset + dumped
        dump.writerow([self.key, *before, dumped, self.heat, self.work,
                       self.reset, self.source + 8])


def main():
    with ExitStack() as files:
        def table(name, fields):
            f = files.enter_context(open(name, "w", newline=""))
            w = csv.writer(f, lineterminator="\n")
            w.writerow(fields.split())
            return w

        cases = csv.DictReader(files.enter_context(open("cases.csv", newline="")))
        records = table("records.csv", "id mx my mh mk fx fy fh fk")
        ledger = table("ledger.csv", "id stage material reader remote heat work reset input")
        dump = table("dump.csv", "id material reader remote dump heat work reset input")
        seen = set()
        for case in cases:
            rig = Rig(case)
            assert rig.key and rig.key not in seen
            seen.add(rig.key)
            row = [rig.key]
            for cell, stage in ((1, "M"), (2, "F")):
                if cell == 2:
                    rig.release()
                for line in COST:
                    rig.feed(line, cell)
                row.extend(rig.snapshot(stage, ledger))
            records.writerow(row)
            rig.finish(dump)


if __name__ == "__main__":
    main()
