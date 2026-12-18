; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun k () Real)
(declare-fun q () Real)
(declare-fun t () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (>= k 0.0))
(assert
 (>= q 0.0))
(assert
 (let ((?x83 (* k q)))
 (= (* t b) ?x83)))
(assert
 (<= (* (* (* 2.0 k) t) q) (+ a (* (* b t) t))))
(assert
 (let ((?x62 (* a b)))
(> (* (* (* k k) q) q) ?x62)))
(check-sat)
