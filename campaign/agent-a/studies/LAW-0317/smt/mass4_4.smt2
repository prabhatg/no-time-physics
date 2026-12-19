; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (> i 0))
(assert
 (> j 0))
(assert
 (< i 4))
(assert
 (< j 4))
(assert
 (let ((?x117 (* i j)))
 (= ?x117 4)))
(assert
 (= (* (- 4 i) (- 4 j)) 4))
(check-sat)
