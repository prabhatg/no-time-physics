; benchmark generated from python API
(set-info :status unknown)
(declare-fun p1 () Int)
(declare-fun p0 () Int)
(declare-fun q1 () Int)
(declare-fun q0 () Int)
(assert
 (and (distinct p0 p1) true))
(assert
 (and (distinct q0 q1) true))
(assert
 (let (($x31 (>= p0 0)))
 (and $x31 (< p0 2))))
(assert
 (let (($x58 (>= p1 0)))
 (and $x58 (< p1 2))))
(assert
 (let (($x25 (>= q0 0)))
 (and $x25 (< q0 2))))
(assert
 (let (($x73 (>= q1 0)))
 (and $x73 (< q1 2))))
(assert
 (and (= (< p1 p0) (< q1 q0))))
(assert
 (or (and (distinct p0 q0) true) (and (distinct p1 q1) true)))
(check-sat)
