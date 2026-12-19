; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun u () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> z 0.0))
(assert
 (let ((?x289 (* z u)))
 (= x ?x289)))
(assert
 (let ((?x247 (* y u)))
 (= ?x247 z)))
(assert
 (let ((?x244 (* z z)))
(let ((?x233 (* x y)))
(and (distinct ?x233 ?x244) true))))
(check-sat)
