(declare-const k Real)(declare-const e Real)(declare-const c Real)(declare-const w Real)(assert (= w (+ (- k e) c)))(assert (not (= (+ w e) (+ k c))))
(check-sat)
