; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun z () Real)
(assert
 (= (+ (* x a) (* y c)) 1.0))
(assert
 (= (+ (* y a) (* z c)) 2.0))
(assert
 (let ((?x22 (* y y)))
 (let ((?x21 (* x z)))
 (let ((?x23 (- ?x21 ?x22)))
 (and (distinct ?x23 0.0) true)))))
(assert
 (let (($x172 (= c a)))
(and (distinct $x172 (= (- (+ (* 2.0 x) y) z) 0.0)) true)))
(check-sat)
