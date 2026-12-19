; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (> i 0))
(assert
 (> j 0))
(assert
 (< i 3))
(assert
 (< j 3))
(assert
 (let ((?x117 (* i j)))
 (= ?x117 4)))
(assert
 (= (* (- 3 i) (- 3 j)) 4))
(check-sat)
