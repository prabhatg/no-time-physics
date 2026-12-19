; benchmark generated from python API
(set-info :status unknown)
(declare-fun p6 () Int)
(declare-fun p5 () Int)
(declare-fun p4 () Int)
(declare-fun p3 () Int)
(declare-fun p2 () Int)
(declare-fun p1 () Int)
(declare-fun p0 () Int)
(declare-fun q6 () Int)
(declare-fun q5 () Int)
(declare-fun q4 () Int)
(declare-fun q3 () Int)
(declare-fun q2 () Int)
(declare-fun q1 () Int)
(declare-fun q0 () Int)
(assert
 (and (distinct p0 p1 p2 p3 p4 p5 p6) true))
(assert
 (and (distinct q0 q1 q2 q3 q4 q5 q6) true))
(assert
 (let (($x31 (>= p0 0)))
 (and $x31 (< p0 7))))
(assert
 (let (($x58 (>= p1 0)))
 (and $x58 (< p1 7))))
(assert
 (let (($x109 (>= p2 0)))
 (and $x109 (< p2 7))))
(assert
 (let (($x202 (>= p3 0)))
 (and $x202 (< p3 7))))
(assert
 (let (($x195 (>= p4 0)))
 (and $x195 (< p4 7))))
(assert
 (let (($x110 (>= p5 0)))
 (and $x110 (< p5 7))))
(assert
 (let (($x43 (>= p6 0)))
 (and $x43 (< p6 7))))
(assert
 (let (($x25 (>= q0 0)))
 (and $x25 (< q0 7))))
(assert
 (let (($x73 (>= q1 0)))
 (and $x73 (< q1 7))))
(assert
 (let (($x113 (>= q2 0)))
 (and $x113 (< q2 7))))
(assert
 (let (($x151 (>= q3 0)))
 (and $x151 (< q3 7))))
(assert
 (let (($x115 (>= q4 0)))
 (and $x115 (< q4 7))))
(assert
 (let (($x197 (>= q5 0)))
 (and $x197 (< q5 7))))
(assert
 (let (($x256 (>= q6 0)))
 (and $x256 (< q6 7))))
(assert
 (and (= (< p1 p0) (< q1 q0)) (= (< p2 p0) (< q2 q0)) (= (< p2 p1) (< q2 q1)) (= (< p3 p0) (< q3 q0)) (= (< p3 p1) (< q3 q1)) (= (< p3 p2) (< q3 q2)) (= (< p4 p0) (< q4 q0)) (= (< p4 p1) (< q4 q1)) (= (< p4 p2) (< q4 q2)) (= (< p4 p3) (< q4 q3)) (= (< p5 p0) (< q5 q0)) (= (< p5 p1) (< q5 q1)) (= (< p5 p2) (< q5 q2)) (= (< p5 p3) (< q5 q3)) (= (< p5 p4) (< q5 q4)) (= (< p6 p0) (< q6 q0)) (= (< p6 p1) (< q6 q1)) (= (< p6 p2) (< q6 q2)) (= (< p6 p3) (< q6 q3)) (= (< p6 p4) (< q6 q4)) (= (< p6 p5) (< q6 q5))))
(assert
 (or (and (distinct p0 q0) true) (and (distinct p1 q1) true) (and (distinct p2 q2) true) (and (distinct p3 q3) true) (and (distinct p4 q4) true) (and (distinct p5 q5) true) (and (distinct p6 q6) true)))
(check-sat)
