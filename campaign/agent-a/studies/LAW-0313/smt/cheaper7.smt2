; benchmark generated from python API
(set-info :status unknown)
(declare-fun s0 () Int)
(declare-fun s1 () Int)
(declare-fun s2 () Int)
(declare-fun s3 () Int)
(declare-fun s4 () Int)
(declare-fun s5 () Int)
(declare-fun s6 () Int)
(assert
 (let (($x103 (>= s0 0)))
 (and $x103 (< s0 3))))
(assert
 (let (($x1352 (>= s1 0)))
 (and $x1352 (< s1 3))))
(assert
 (let (($x674 (>= s2 0)))
 (and $x674 (< s2 3))))
(assert
 (let (($x28228 (>= s3 0)))
 (and $x28228 (< s3 3))))
(assert
 (let (($x330 (>= s4 0)))
 (and $x330 (< s4 3))))
(assert
 (let (($x7289 (>= s5 0)))
 (and $x7289 (< s5 3))))
(assert
 (let (($x20941 (>= s6 0)))
 (and $x20941 (< s6 3))))
(assert
 (let ((?x6433 (ite (= s6 1) 0 3)))
(let ((?x8828 (ite (= s5 s6) 0 3)))
(let ((?x1592 (ite (= s4 s5) 0 3)))
(let ((?x243 (ite (= s3 s4) 0 3)))
(let ((?x24003 (ite (= s2 s3) 0 3)))
(let ((?x25055 (ite (= s1 s2) 0 3)))
(let ((?x9337 (ite (= s0 s1) 0 3)))
(let ((?x5626 (ite (= s0 1) 0 3)))
(let ((?x25526 (ite (= s6 0) 0 1)))
(let ((?x40 (ite (= s5 0) 0 1)))
(let ((?x28229 (ite (= s4 0) 0 1)))
(let ((?x5498 (ite (= s3 0) 0 1)))
(let ((?x29246 (ite (= s2 0) 0 1)))
(let ((?x5446 (ite (= s1 0) 0 1)))
(let ((?x10296 (ite (= s0 0) 0 1)))
(let ((?x25274 (+ ?x10296 ?x5446 ?x29246 ?x5498 ?x28229 ?x40 ?x25526 ?x5626 ?x9337 ?x25055 ?x24003 ?x243 ?x1592 ?x8828 ?x6433)))
(< ?x25274 6))))))))))))))))))
(check-sat)
