; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x63 (* z z)))
 (let ((?x23 (+ (+ (* x x) (* y y)) ?x63)))
 (> ?x23 0.0))))
(assert
 (let ((?x63 (* z z)))
 (>= ?x63 (* (/ 598.0 625.0) (+ (+ (* x x) (* y y)) ?x63)))))
(assert
 (let ((?x30 (+ (+ (* (* 3.0 x) x) (* (* 2.0 x) z)) (* (* 2.0 z) z))))
 (>= (* 5.0 (^ (+ x z) 2.0)) (* (* 3.0 (/ 598.0 625.0)) (+ ?x30 (* (* 2.0 y) y))))))
(assert
 (= (/ 2123.0 10000.0) x))
(assert
 (= y 0.0))
(assert
 (= z 1.0))
(check-sat)
