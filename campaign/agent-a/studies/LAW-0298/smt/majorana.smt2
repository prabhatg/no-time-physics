; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(assert
 (let ((?x83 (mod n 2)))
 (= ?x83 1)))
(assert
 (= (mod (* 2 n) 4) 0))
(check-sat)
