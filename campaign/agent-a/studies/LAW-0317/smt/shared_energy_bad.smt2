; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(declare-fun i () Int)
(assert
 (let ((?x60 (+ i j)))
 (= ?x60 4)))
(assert
 (= (+ (+ i j) 1) 4))
(check-sat)
