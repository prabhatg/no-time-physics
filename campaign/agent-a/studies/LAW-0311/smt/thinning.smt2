; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> p 0.0))
(assert
 (> q 0.0))
(assert
 (let ((?x73 (* p x)))
 (= (* (* y p) q) ?x73)))
(assert
 (and (distinct (* y q) x) true))
(check-sat)
