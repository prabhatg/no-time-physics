; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun r () Real)
(assert
 (> p 1.0))
(assert
 (let ((?x278 (* p q)))
 (> ?x278 1.0)))
(assert
 (let ((?x207 (* p r)))
 (> ?x207 1.0)))
(assert
 (= (* (* (* p p) q) r) 1.0))
(check-sat)
