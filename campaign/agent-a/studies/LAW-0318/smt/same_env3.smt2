; benchmark generated from python API
(set-info :status unknown)
(declare-fun p2 () Int)
(declare-fun p1 () Int)
(declare-fun p0 () Int)
(assert
 (let ((?x49 (+ (* p0 1) (* p1 1) (* p2 0))))
 (= ?x49 1)))
(assert
 (let ((?x29 (+ (* p0 (- 1)) (* p1 0) (* p2 1))))
 (= ?x29 0)))
(assert
 (let ((?x47 (+ (* p0 0) (* p1 (- 1)) (* p2 (- 1)))))
 (= ?x47 (- 1))))
(assert
 (let ((?x49 (+ (* p0 1) (* p1 1) (* p2 0))))
 (= ?x49 0)))
(assert
 (let ((?x29 (+ (* p0 (- 1)) (* p1 0) (* p2 1))))
 (= ?x29 0)))
(assert
 (let ((?x47 (+ (* p0 0) (* p1 (- 1)) (* p2 (- 1)))))
(= ?x47 0)))
(check-sat)
