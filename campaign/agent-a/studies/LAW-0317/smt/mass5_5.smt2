; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (> i 0))
(assert
 (> j 0))
(assert
 (< i 5))
(assert
 (< j 5))
(assert
 (let ((?x40 (* i j)))
 (= ?x40 4)))
(assert
 (= (* (- 5 i) (- 5 j)) 4))
(check-sat)
