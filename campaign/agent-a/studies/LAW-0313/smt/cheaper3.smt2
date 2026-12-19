; benchmark generated from python API
(set-info :status unknown)
(declare-fun s0 () Int)
(declare-fun s1 () Int)
(declare-fun s2 () Int)
(assert
 (let (($x6433 (>= s0 0)))
 (and $x6433 (< s0 3))))
(assert
 (let (($x612 (>= s1 0)))
 (and $x612 (< s1 3))))
(assert
 (let (($x41 (>= s2 0)))
 (and $x41 (< s2 3))))
(assert
 (let ((?x4152 (ite (= s2 1) 0 3)))
(let ((?x25055 (ite (= s1 s2) 0 3)))
(let ((?x9337 (ite (= s0 s1) 0 3)))
(let ((?x5626 (ite (= s0 1) 0 3)))
(let ((?x29246 (ite (= s2 0) 0 1)))
(let ((?x5446 (ite (= s1 0) 0 1)))
(let ((?x10296 (ite (= s0 0) 0 1)))
(let ((?x24873 (+ ?x10296 ?x5446 ?x29246 ?x5626 ?x9337 ?x25055 ?x4152)))
(< ?x24873 3))))))))))
(check-sat)
