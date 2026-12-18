; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(assert
 (let (($x138 (= a 1.0)))
 (or (= (/ 1.0 2.0) a) $x138 (= (/ 3.0 2.0) a))))
(assert
 (let ((?x37 (- (+ (- 3.0 (* 27.0 a)) (* (* 24.0 a) (+ a 1.0))) (* (* (* 4.0 a) (+ a 1.0)) (+ a 2.0)))))
(and (distinct ?x37 0.0) true)))
(check-sat)
