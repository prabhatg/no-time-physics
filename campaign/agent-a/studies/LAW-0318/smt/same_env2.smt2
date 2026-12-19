; benchmark generated from python API
(set-info :status unknown)
(declare-fun p0 () Int)
(assert
 (let ((?x8 (+ (* p0 1))))
 (= ?x8 1)))
(assert
 (let ((?x11 (+ (* p0 (- 1)))))
 (= ?x11 (- 1))))
(assert
 (let ((?x8 (+ (* p0 1))))
 (= ?x8 0)))
(assert
 (let ((?x11 (+ (* p0 (- 1)))))
(= ?x11 0)))
(check-sat)
