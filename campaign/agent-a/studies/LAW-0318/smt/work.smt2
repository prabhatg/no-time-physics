; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun x () Real)
(declare-fun q () Real)
(assert
 (let ((?x556 (+ x p)))
 (let ((?x333 (^ ?x556 2.0)))
 (= (- ?x333 (^ (+ x q) 2.0)) (- (^ (- (+ x (* 2.0 p)) q) 2.0) ?x333)))))
(assert
 (and (distinct p q) true))
(check-sat)
