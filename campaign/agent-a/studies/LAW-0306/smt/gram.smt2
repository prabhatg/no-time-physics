; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun v () Real)
(assert
 (= (+ (* x x) (* y y)) 1.0))
(assert
 (let ((?x160 (* v v)))
(let ((?x85 (+ 1.0 ?x160)))
(> (^ (+ x (* v y)) 2.0) ?x85))))
(check-sat)
