; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun q () Real)
(declare-fun a () Real)
(declare-fun p () Real)
(assert
 (let ((?x60 (* q b)))
 (let ((?x93 (* p a)))
 (= ?x93 ?x60))))
(assert
 (and (distinct (+ (- p (* p a)) (* q b)) p) true))
(check-sat)
