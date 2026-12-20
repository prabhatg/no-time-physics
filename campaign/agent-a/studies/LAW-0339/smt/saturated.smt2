; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun t () Real)
(assert
 (= x 1.0))
(assert
 (= y 1.0))
(assert
 (< t 1.0))
(assert
 (let ((?x76 (* t t)))
(let ((?x22 (* y y)))
(let ((?x83 (- (- (+ 1.0 (* (* (* 2.0 x) y) t)) (* x x)) ?x22)))
(>= (- ?x83 ?x76) 0.0)))))
(check-sat)
