; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun p () Real)
(assert
 (> q 0.0))
(assert
 (< q 1.0))
(assert
 (> p 0.0))
(assert
 (let ((?x31 (* p q)))
(<= p ?x31)))
(check-sat)
