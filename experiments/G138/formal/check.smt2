(declare-const a Real)(declare-const b Real)(declare-const p Real)(assert (not (= (+ (- (* 2 p) (+ a b)) a b) (* 2 p))))
(check-sat)
