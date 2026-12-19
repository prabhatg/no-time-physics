; benchmark generated from python API
(set-info :status unknown)
(declare-fun s0 () Int)
(assert
 (let (($x6433 (>= s0 0)))
 (and $x6433 (< s0 3))))
(assert
 (let ((?x5626 (ite (= s0 1) 0 3)))
(let ((?x10296 (ite (= s0 0) 0 1)))
(let ((?x11960 (+ ?x10296 ?x5626 ?x5626)))
(< ?x11960 1)))))
(check-sat)
