; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (> i 0))
(assert
 (> j 0))
(assert
 (< i 25))
(assert
 (< j 1))
(assert
 (let ((?x124 (* i j)))
 (= ?x124 4)))
(assert
 (= (* (- 25 i) (- 1 j)) 4))
(check-sat)
