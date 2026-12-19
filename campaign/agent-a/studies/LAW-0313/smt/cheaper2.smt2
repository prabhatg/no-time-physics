; benchmark generated from python API
(set-info :status unknown)
(declare-fun s0 () Int)
(declare-fun s1 () Int)
(assert
 (let (($x6433 (>= s0 0)))
 (and $x6433 (< s0 3))))
(assert
 (let (($x612 (>= s1 0)))
 (and $x612 (< s1 3))))
(assert
 (let ((?x25541 (ite (= s1 1) 0 3)))
(let ((?x9337 (ite (= s0 s1) 0 3)))
(let ((?x5626 (ite (= s0 1) 0 3)))
(let ((?x5446 (ite (= s1 0) 0 1)))
(let ((?x10296 (ite (= s0 0) 0 1)))
(let ((?x4524 (+ ?x10296 ?x5446 ?x5626 ?x9337 ?x25541)))
(< ?x4524 2))))))))
(check-sat)
