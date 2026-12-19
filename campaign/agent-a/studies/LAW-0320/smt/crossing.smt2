; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Real)
(declare-fun m () Real)
(declare-fun r () Real)
(assert
 (> j 0.0))
(assert
 (> m 0.0))
(assert
 (let ((?x515 (* 4.0 m)))
 (let ((?x999 (* (* j (+ j 1.0)) r)))
 (= ?x999 ?x515))))
(assert
 (let ((?x943 (* 2.0 m)))
(and (distinct (/ (* (* j (+ j 1.0)) r) 2.0) ?x943) true)))
(check-sat)
