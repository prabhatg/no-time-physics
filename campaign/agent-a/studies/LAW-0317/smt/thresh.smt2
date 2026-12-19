; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun m () Real)
(declare-fun x () Real)
(assert
 (let ((?x52 (* a b)))
 (>= ?x52 0.0)))
(assert
 (let ((?x76 (* m m)))
 (= (* (* (* a b) x) (- 1.0 x)) ?x76)))
(assert
 (let ((?x52 (* a b)))
(< ?x52 (* (* 4.0 m) m))))
(check-sat)
