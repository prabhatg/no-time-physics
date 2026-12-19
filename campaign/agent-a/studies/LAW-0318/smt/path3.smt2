; benchmark generated from python API
(set-info :status unknown)
(declare-fun p2 () Int)
(declare-fun p1 () Int)
(declare-fun p0 () Int)
(declare-fun set0 () Bool)
(declare-fun set2 () Bool)
(declare-fun set1 () Bool)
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
 set0)
(assert
 (not set2))
(assert
 (let (($x19 (<= p0 0)))
 (let (($x16 (not set1)))
 (let (($x17 (and set0 $x16)))
 (ite $x17 $x19 (ite (and set1 (not set0)) (>= p0 0) true))))))
(assert
 (let (($x11 (<= p1 0)))
 (let (($x8 (not set2)))
 (let (($x14 (and set0 $x8)))
 (ite $x14 $x11 (ite (and set2 (not set0)) (>= p1 0) true))))))
(assert
 (let (($x36 (<= p2 0)))
(let (($x8 (not set2)))
(let (($x40 (and set1 $x8)))
(ite $x40 $x36 (ite (and set2 (not set1)) (>= p2 0) true))))))
(check-sat)
