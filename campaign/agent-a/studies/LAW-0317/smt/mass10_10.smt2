; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (> i 0))
(assert
 (> j 0))
(assert
 (< i 10))
(assert
 (< j 10))
(assert
 (let ((?x124 (* i j)))
 (= ?x124 4)))
(assert
 (= (* (- 10 i) (- 10 j)) 4))
(check-sat)
