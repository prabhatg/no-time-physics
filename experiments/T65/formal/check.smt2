(declare-const x Int) (declare-const y Int) (assert (and (>= x 0) (<= x 12) (>= y 0) (<= y 12) (distinct x y) (= (mod (* 4 (- x y)) 13) 0)))
(check-sat)
