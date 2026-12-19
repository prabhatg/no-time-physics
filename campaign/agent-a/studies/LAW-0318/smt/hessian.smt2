; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun t () Real)
(assert
 (> k 0.0))
(assert
 (> b 0.0))
(assert
 (let ((?x79 (* k k)))
 (>= (* a b) ?x79)))
(assert
 (< (+ (- a (* (* 2.0 k) t)) (* (* b t) t)) 0.0))
(check-sat)
