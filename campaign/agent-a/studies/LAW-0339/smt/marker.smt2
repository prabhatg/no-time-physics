; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun t () Real)
(assert
 (= (/ 1.0 2.0) x))
(assert
 (= (/ 1.0 2.0) y))
(assert
 (< t 0.0))
(assert
 (let ((?x83 (* t t)))
(let ((?x27 (* y y)))
(let ((?x22 (- (- (+ 1.0 (* (* (* 2.0 x) y) t)) (* x x)) ?x27)))
(>= (- ?x22 ?x83) 0.0)))))
(check-sat)
