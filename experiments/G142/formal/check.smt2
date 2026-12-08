(declare-const h Int)(declare-const n Int)(declare-const c Int)(assert (and (>= n 0) (>= h 0) (<= h n) (< h c) (or (> (+ h 1) (+ n 1)) (> (+ h 1) c))))
(check-sat)
