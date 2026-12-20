; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= x 1.0))
(assert
 (= y 3.0))
(assert
 (= z 5.0))
(assert
 (< x y))
(assert
 (< y z))
(assert
 (let ((?x121 (* y y)))
 (let ((?x151 (* x x)))
 (< ?x151 ?x121))))
(assert
 (let ((?x140 (* z z)))
 (let ((?x121 (* y y)))
 (< ?x121 ?x140))))
(assert
 (and (distinct (- z x) (- (* z z) (* x x))) true))
(check-sat)
