; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 1.0))
(assert
 (= (/ 1.0 3.0) y))
(assert
 (let ((?x38 (+ x y)))
 (let ((?x32 (^ ?x38 2.0)))
 (> (* 2.0 (+ (* x x) (* y y))) ?x32))))
(assert
 (let ((?x38 (+ x y)))
(let ((?x32 (^ ?x38 2.0)))
(< (* (* 4.0 x) y) ?x32))))
(check-sat)
