; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Int)
(declare-fun u () Int)
(assert
 (let ((?x40 (+ u v)))
 (= ?x40 0)))
(assert
 (= (mod (+ u v) 2) 1))
(check-sat)
