; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(declare-fun l () Int)
(declare-fun n () Int)
(declare-fun o () Int)
(assert
 (= i 0))
(assert
 (let ((?x69 (+ i 1)))
 (= j ?x69)))
(assert
 (let ((?x69 (+ i 1)))
 (= l ?x69)))
(assert
 (= n (+ l 1)))
(assert
 (= o (+ n 1)))
(assert
 (> (- o j) 1))
(check-sat)
