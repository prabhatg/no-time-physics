(set-logic QF_LRA)
(declare-const a Real)(declare-const b Real)(declare-const d Real)(declare-const off Real)
(assert (not (= (- (+ b d off) (+ a d)) (- (+ b off) a))))(check-sat)
