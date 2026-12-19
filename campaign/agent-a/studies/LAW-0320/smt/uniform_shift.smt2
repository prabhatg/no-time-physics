; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun q () Real)
(declare-fun x () Real)
(assert
 (let ((?x658 (* s s)))
 (= ?x658 1.0)))
(assert
 (let ((?x1060 (- (^ (- (+ x q) (/ s 4.0)) 2.0) (^ (+ x q) 2.0))))
(and (distinct (* 16.0 ?x1060) (- 1.0 (* (* 8.0 s) (+ x q)))) true)))
(check-sat)
