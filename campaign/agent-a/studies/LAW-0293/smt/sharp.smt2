; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun b () Real)
(declare-fun t () Real)
(declare-fun s () Real)
(assert
 (> k 0.0))
(assert
 (= (/ 4.0 5.0) b))
(assert
 (= t 0.0))
(assert
 (let ((?x27 (* s s)))
 (= (/ 176.0 25.0) ?x27)))
(assert
 (= (* (* 2.0 k) (+ b t)) (- (+ (* s s) (* t t)) (* b b))))
(assert
 (and (distinct k 4.0) true))
(check-sat)
