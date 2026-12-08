(declare-const a Real) (declare-const b Real) (declare-const c Real) (assert (= a (* b c))) (assert (and (>= b 0) (<= b 1) (>= c 0) (<= c 1) (> a c)))
(check-sat)
