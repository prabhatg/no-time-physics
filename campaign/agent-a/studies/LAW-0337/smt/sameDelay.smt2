; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun c () Real)
(declare-fun a () Real)
(assert
 (= z 1.0))
(assert
 (= y 1.0))
(assert
 (< x 0.0))
(assert
 (let ((?x22 (* y y)))
 (let ((?x21 (* x z)))
 (let ((?x23 (- ?x21 ?x22)))
 (< ?x23 0.0)))))
(assert
 (= (+ (* x a) (* y c)) 1.0))
(assert
 (= (+ (* y a) (* z c)) 0.0))
(assert
 (and (distinct a (- 1.0)) true))
(assert
 (> (- c a) 0.0))
(check-sat)
