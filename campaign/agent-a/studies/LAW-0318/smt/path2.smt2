; benchmark generated from python API
(set-info :status unknown)
(declare-fun p0 () Int)
(declare-fun set0 () Bool)
(declare-fun set1 () Bool)
(assert
 (let ((?x8 (+ (* p0 1))))
 (= ?x8 1)))
(assert
 (let ((?x11 (+ (* p0 (- 1)))))
 (= ?x11 (- 1))))
(assert
 set0)
(assert
 (not set1))
(assert
 (let (($x19 (<= p0 0)))
(let (($x16 (not set1)))
(let (($x17 (and set0 $x16)))
(ite $x17 $x19 (ite (and set1 (not set0)) (>= p0 0) true))))))
(check-sat)
