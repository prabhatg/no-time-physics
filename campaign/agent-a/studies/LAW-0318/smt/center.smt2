; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun x () Real)
(declare-fun l () Real)
(declare-fun r () Real)
(assert
 (= (- r l) (- x (/ (- 1.0 s) 2.0))))
(assert
 (and (distinct (- (- r (/ s 4.0)) (+ l (/ s 4.0))) (- x (/ 1.0 2.0))) true))
(check-sat)
