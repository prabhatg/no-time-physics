; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun t () Real)
(assert
 (let ((?x134 (+ (* (* 3.0 (- (* t t) (* (- x) (- x)))) a) (* (* 6.0 (- x)) (- b)))))
(let ((?x128 (+ (* (* 3.0 (- (* t t) (* x x))) a) (* (* 6.0 x) b))))
(and (distinct ?x128 ?x134) true))))
(check-sat)
