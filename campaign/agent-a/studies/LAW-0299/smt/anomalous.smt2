; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Int)
(declare-fun y () Int)
(declare-fun n () Int)
(assert
 (= x 3))
(assert
 (= y 4))
(assert
 (= n 1))
(assert
 (let ((?x95 (* n n)))
(let ((?x73 (+ 25 ?x95)))
(and (distinct (+ (* x x) (* y y)) ?x73) true))))
(check-sat)
