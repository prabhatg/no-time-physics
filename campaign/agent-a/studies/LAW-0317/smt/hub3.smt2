; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(declare-fun l () Int)
(declare-fun n () Int)
(declare-fun o () Int)
(assert
 (>= i 1))
(assert
 (>= j 1))
(assert
 (>= l 1))
(assert
 (>= n 1))
(assert
 (>= o 1))
(assert
 (let ((?x43 (+ i j)))
 (= ?x43 (+ (+ l n) o))))
(assert
 (let ((?x43 (+ i j)))
(= ?x43 3)))
(check-sat)
