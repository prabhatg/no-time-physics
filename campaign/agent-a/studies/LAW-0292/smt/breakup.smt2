; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> d 0.0))
(assert
 (let ((?x53 (* y y)))
 (= ?x53 (+ (^ (+ 1.0 d) 2.0) (* x x)))))
(assert
 (>= (^ (+ y (* 2.0 d)) 2.0) (+ (* 9.0 (^ (+ 1.0 d) 2.0)) (* x x))))
(assert
 (let ((?x54 (* d y)))
(< ?x54 (- (* 2.0 (^ (+ 1.0 d) 2.0)) (* d d)))))
(check-sat)
