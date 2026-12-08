(declare-const c Real)
(assert (not (= (+ (/ (+ 1 c) 4) (/ (- 1 c) 4)) (/ 1 2))))
(check-sat)
