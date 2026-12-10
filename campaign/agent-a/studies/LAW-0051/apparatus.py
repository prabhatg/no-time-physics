"""Independent packet apparatus for LAW-0051. Run in the directory with cases.csv.

The three source feeders and the return paths terminate at physical receivers.
Only records.csv is available to the instrument. truth.csv retains the winding,
energy sinks and latch audit. Counts are signed only on the Y register.
"""
import csv
from collections import deque
from contextlib import ExitStack

COST = {"x": 12, "y": 20, "h": 15}
PACKETS = ("nx", "ny", "nh", "returned", "exported", "initial", "final",
           "dump", "reverse", "parasitic", "bypass", "misroute")
VISIBLE = "q x h inlet outlet k0 k1 b j".split()
AUDIT = ("y forward backward shunted work friction disposal preload hidden "
         "drain reset total").split()


class Store:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity
        self.packets = deque()

    def put(self, energy):
        if len(self.packets) >= self.capacity:
            raise OverflowError(f"{self.name} exceeded {self.capacity} packets")
        self.packets.append(energy)

    def take(self):
        if not self.packets:
            raise ValueError(f"{self.name} exhausted before requested transfer")
        return self.packets.popleft()

    def empty_into(self, receiver):
        while self.packets:
            receiver(self.take())

    def charge(self):
        return sum(self.packets)


class Rig:
    def __init__(self):
        self.buffer = Store("end store", 100)
        self.hopper = Store("staging hopper", 4096)
        self.q = self.x = self.h = self.y = 0
        self.forward = self.backward = self.shunted = 0
        self.work = self.friction = self.disposal = 0
        self.inlet = self.outlet = self.preload = self.hidden = 0
        self.total = self.latch_fuel = 10
        self.reset = self.drain = 0

    def source(self, line, count):
        # Independent magazines run to exhaustion. Only fresh source entries
        # pass through the supply meter. X and H go straight to their sinks.
        for _ in range(count):
            packet = COST[line]
            self.total += packet
            self.q += packet
            if line == "y":
                self.hopper.put(packet)
            else:
                if line == "x":
                    self.x += 1
                else:
                    self.h += 1
                self.work += packet

    def route_y(self, packet, path):
        if path == "dump":
            self.disposal += packet
            self.shunted += 1
        elif path == "misroute":
            self.friction += packet
            self.shunted += 1
        else:
            if path in ("reverse", "parasitic"):
                self.friction += 4
                packet -= 4
            if path == "reverse":
                self.y -= 1
                self.backward += 1
            else:
                self.y += 1
                self.forward += 1
            self.work += packet

    def check(self):
        assert self.total == (self.latch_fuel + self.reset + self.outlet +
                              self.work + self.friction + self.disposal +
                              self.hopper.charge() + self.buffer.charge() + self.drain)
        assert self.y == self.forward - self.backward
        assert self.latch_fuel + self.reset == 10

    def operate(self, c, zero0, zero1, lost):
        for _ in range(c["initial"]):
            packet = COST["y"]
            self.total += packet
            self.preload += packet
            self.buffer.put(packet)
        k0 = self.buffer.charge() + zero0
        self.buffer.empty_into(self.hopper.put)
        for line in COST:
            self.source(line, c["n" + line])
        for _ in range(c["returned"]):
            packet = COST["y"]
            self.total += packet
            self.inlet += packet
            self.hopper.put(packet)
        for _ in range(c["bypass"]):
            packet = COST["y"]
            self.total += packet
            self.hidden += packet
            self.hopper.put(packet)
        self.check()

        for _ in range(c["exported"]):
            self.outlet += self.hopper.take()
        for _ in range(c["final"]):
            self.buffer.put(self.hopper.take())
        for n in range(c["dump"]):
            self.route_y(self.hopper.take(), "misroute" if n < c["misroute"] else "dump")
        for path in ("reverse", "parasitic"):
            for _ in range(c[path]):
                self.route_y(self.hopper.take(), path)
        self.hopper.empty_into(lambda p: self.route_y(p, "ordinary"))
        self.check()

        # Insulated reset fuel is never counted as drive or process heat.
        # Both heat records are captured before any copy is erased.
        latches = dict(q=self.q, x=self.x, h=self.h, inlet=self.inlet,
                       outlet=self.outlet, k0=k0, k1=self.buffer.charge()+zero1,
                       b=self.disposal+self.friction, j=self.disposal, y=self.y)
        record = {k: latches[k] for k in VISIBLE}
        if lost == "heat":
            record["b"] = ""
        if lost in ("heat", "split"):
            record["j"] = ""
        while latches:
            latches.popitem()
            self.latch_fuel -= 1
            self.reset += 1

        while self.buffer.packets:
            self.drain += self.buffer.take()
        self.check()
        assert self.reset == 10 and self.latch_fuel == 0
        assert self.total == self.q + self.inlet + self.preload + self.hidden + 10
        assert self.total == (self.work + self.outlet + self.friction + self.disposal +
                              self.drain + self.reset)
        return record, {k: getattr(self, k) for k in AUDIT}


def main():
    with ExitStack() as files:
        def table(filename, keys):
            out = files.enter_context(open(filename, "w", newline=""))
            writer = csv.DictWriter(out, fieldnames=["id"] + keys, lineterminator="\n")
            writer.writeheader()
            return writer

        cases = csv.DictReader(files.enter_context(open("cases.csv", newline="")))
        records = table("records.csv", VISIBLE)
        truth = table("truth.csv", AUDIT)
        seen = set()
        for row in cases:
            key = row["id"]
            if not key or key in seen:
                raise ValueError("missing or duplicate specimen identifier")
            seen.add(key)
            c = {k: int(row[k]) for k in PACKETS}
            if min(c.values()) < 0 or c["misroute"] > c["dump"]:
                raise ValueError(f"invalid packet allocation for {key}")
            if row["lost"] not in ("none", "split", "heat"):
                raise ValueError(f"unknown copy loss for {key}")
            try:
                rec, audit = Rig().operate(c, int(row["zero0"]), int(row["zero1"]), row["lost"])
            except (OverflowError, ValueError, AssertionError) as exc:
                raise RuntimeError(f"apparatus failure on {key}: {exc}") from exc
            records.writerow(dict(id=key, **rec))
            truth.writerow(dict(id=key, **audit))


if __name__ == "__main__":
    main()
