; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (let ((?x31 (* y y)))
 (let ((?x30 (* x x)))
 (let ((?x32 (+ ?x30 ?x31)))
 (= ?x32 x)))))
(assert
 (let ((?x31 (* y y)))
(and (distinct (+ (+ (+ (* x x) ?x31) (^ (- 1.0 x) 2.0)) ?x31) 1.0) true)))
(check-sat)
