; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= (+ (+ x (* 2.0 y)) z) 3.0))
(assert
 (let ((?x22 (* y y)))
 (let ((?x21 (* x z)))
 (let ((?x23 (- ?x21 ?x22)))
 (< ?x23 0.0)))))
(assert
 (let ((?x25 (* 2.0 x)))
(let ((?x26 (+ ?x25 y)))
(let ((?x27 (- ?x26 z)))
(and (distinct ?x27 0.0) true)))))
(check-sat)
