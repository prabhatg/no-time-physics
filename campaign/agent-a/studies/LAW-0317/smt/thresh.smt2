; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun m () Real)
(declare-fun x () Real)
(assert
 (let ((?x77 (* a b)))
 (>= ?x77 0.0)))
(assert
 (let ((?x72 (* m m)))
 (= (* (* (* a b) x) (- 1.0 x)) ?x72)))
(assert
 (let ((?x77 (* a b)))
(< ?x77 (* (* 4.0 m) m))))
(check-sat)
