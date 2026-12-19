; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (>= t 0.0))
(assert
 (<= t 1.0))
(assert
 (let ((?x29 (+ a b)))
(let ((?x61 (* b t)))
(let ((?x27 (+ (+ (+ (* a t) (* b (- 1.0 t))) (* a (- 1.0 t))) ?x61)))
(and (distinct ?x27 ?x29) true)))))
(check-sat)
