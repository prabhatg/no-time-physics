; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (let ((?x58 (* y y)))
 (let ((?x47 (* x x)))
 (let ((?x69 (+ ?x47 ?x58)))
 (= ?x69 1.0)))))
(assert
 (let ((?x58 (* y y)))
 (let ((?x47 (* x x)))
 (let ((?x69 (+ ?x47 ?x58)))
 (= a ?x69)))))
(assert
 (= b (- (* x y) (* y x))))
(assert
 (or (and (distinct a 1.0) true) (and (distinct b 0.0) true)))
(check-sat)
