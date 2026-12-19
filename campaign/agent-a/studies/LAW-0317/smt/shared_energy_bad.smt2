; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(declare-fun i () Int)
(assert
 (let ((?x92 (+ i j)))
 (= ?x92 4)))
(assert
 (= (+ (+ i j) 1) 4))
(check-sat)
