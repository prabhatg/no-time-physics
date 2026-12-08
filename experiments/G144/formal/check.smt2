(declare-const k Real)(declare-const e Real)(declare-const c Real)(declare-const w Real)(assert (= w (+ (- k e) c)))(assert (not (= (+ (- k e) (- c w)) 0)))
(check-sat)
