; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Int)
(declare-fun u () Int)
(assert
 (let ((?x12 (+ u v)))
 (= ?x12 0)))
(assert
 (= u 1))
(assert
 (= (mod (+ u v) 2) 0))
(check-sat)
