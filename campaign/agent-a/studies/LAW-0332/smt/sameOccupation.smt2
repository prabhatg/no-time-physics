; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun t () Real)
(declare-fun q () Real)
(assert
 (> b 0.0))
(assert
 (let ((?x51 (+ 1.0 b)))
 (= (* t b) ?x51)))
(assert
 (let ((?x51 (+ 1.0 b)))
 (= (* q b) ?x51)))
(assert
 (and (distinct t q) true))
(check-sat)
