; benchmark generated from python API
(set-info :status unknown)
(declare-fun s0 () Int)
(declare-fun s1 () Int)
(declare-fun s2 () Int)
(declare-fun s3 () Int)
(declare-fun s4 () Int)
(declare-fun s5 () Int)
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
 (let (($x5028 (>= s3 0)))
 (and $x5028 (< s3 3))))
(assert
 (let (($x330 (>= s4 0)))
 (and $x330 (< s4 3))))
(assert
 (let (($x25274 (>= s5 0)))
 (and $x25274 (< s5 3))))
(assert
 (let ((?x20757 (ite (= s5 1) 0 3)))
(let ((?x1592 (ite (= s4 s5) 0 3)))
(let ((?x243 (ite (= s3 s4) 0 3)))
(let ((?x24003 (ite (= s2 s3) 0 3)))
(let ((?x25055 (ite (= s1 s2) 0 3)))
(let ((?x9337 (ite (= s0 s1) 0 3)))
(let ((?x5626 (ite (= s0 1) 0 3)))
(let ((?x40 (ite (= s5 0) 0 1)))
(let ((?x28229 (ite (= s4 0) 0 1)))
(let ((?x5498 (ite (= s3 0) 0 1)))
(let ((?x29246 (ite (= s2 0) 0 1)))
(let ((?x5446 (ite (= s1 0) 0 1)))
(let ((?x10296 (ite (= s0 0) 0 1)))
(let ((?x292 (+ ?x10296 ?x5446 ?x29246 ?x5498 ?x28229 ?x40 ?x5626 ?x9337 ?x25055 ?x24003 ?x243 ?x1592 ?x20757)))
(< ?x292 6))))))))))))))))
(check-sat)
