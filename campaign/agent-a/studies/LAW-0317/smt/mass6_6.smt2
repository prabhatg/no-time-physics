; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (> i 0))
(assert
 (> j 0))
(assert
 (< i 6))
(assert
 (< j 6))
(assert
 (let ((?x124 (* i j)))
 (= ?x124 4)))
(assert
 (= (* (- 6 i) (- 6 j)) 4))
(check-sat)
