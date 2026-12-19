; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun x () Real)
(declare-fun c () Real)
(declare-fun a () Real)
(assert
 (let ((?x22 (* y y)))
 (let ((?x21 (* x z)))
 (let ((?x23 (- ?x21 ?x22)))
 (= ?x23 0.0)))))
(assert
 (let ((?x25 (* 2.0 x)))
 (let ((?x26 (+ ?x25 y)))
 (let ((?x27 (- ?x26 z)))
 (= ?x27 0.0)))))
(assert
 (= (+ (* x a) (* y c)) 1.0))
(assert
 (= (+ (* y a) (* z c)) 2.0))
(assert
 (and (distinct a c) true))
(check-sat)
