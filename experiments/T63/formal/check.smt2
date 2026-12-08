(declare-const x Real) (declare-const a Real) (declare-const b Real) (assert (= (+ a b) 1)) (assert (not (= (+ (/ (+ a b x) 2) (/ (- (+ a b) x) 2)) 1)))
(check-sat)
