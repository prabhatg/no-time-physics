; benchmark generated from python API
(set-info :status unknown)
(declare-fun p2 () Int)
(declare-fun p1 () Int)
(declare-fun p0 () Int)
(declare-fun q2 () Int)
(declare-fun q1 () Int)
(declare-fun q0 () Int)
(assert
 (and (distinct p0 p1 p2) true))
(assert
 (and (distinct q0 q1 q2) true))
(assert
 (let (($x31 (>= p0 0)))
 (and $x31 (< p0 3))))
(assert
 (let (($x58 (>= p1 0)))
 (and $x58 (< p1 3))))
(assert
 (let (($x109 (>= p2 0)))
 (and $x109 (< p2 3))))
(assert
 (let (($x25 (>= q0 0)))
 (and $x25 (< q0 3))))
(assert
 (let (($x73 (>= q1 0)))
 (and $x73 (< q1 3))))
(assert
 (let (($x113 (>= q2 0)))
 (and $x113 (< q2 3))))
(assert
 (and (= (< p1 p0) (< q1 q0)) (= (< p2 p0) (< q2 q0)) (= (< p2 p1) (< q2 q1))))
(assert
 (or (and (distinct p0 q0) true) (and (distinct p1 q1) true) (and (distinct p2 q2) true)))
(check-sat)
