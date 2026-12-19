; benchmark generated from python API
(set-info :status unknown)
(declare-fun s5 () Int)
(declare-fun s4 () Int)
(declare-fun s3 () Int)
(declare-fun s2 () Int)
(declare-fun s1 () Int)
(declare-fun s0 () Int)
(assert
 (let ((?x20757 (ite (= s5 1) 0 3)))
 (let ((?x1592 (ite (= s4 s5) 0 3)))
 (let ((?x243 (ite (= s3 s4) 0 3)))
 (let ((?x24003 (ite (= s2 s3) 0 3)))
 (let ((?x25055 (ite (= s1 s2) 0 3)))
 (let ((?x9337 (ite (= s0 s1) 0 3)))
 (let ((?x5626 (ite (= s0 1) 0 3)))
 (let (($x2238 (= s5 0)))
 (let ((?x40 (ite $x2238 0 1)))
 (let (($x283 (= s4 0)))
 (let ((?x28229 (ite $x283 0 1)))
 (let (($x9896 (= s3 0)))
 (let ((?x5498 (ite $x9896 0 1)))
 (let (($x8634 (= s2 0)))
 (let ((?x29246 (ite $x8634 0 1)))
 (let (($x326 (= s1 0)))
 (let ((?x5446 (ite $x326 0 1)))
 (let (($x306 (= s0 0)))
 (let ((?x10296 (ite $x306 0 1)))
 (let ((?x292 (+ ?x10296 ?x5446 ?x29246 ?x5498 ?x28229 ?x40 ?x5626 ?x9337 ?x25055 ?x24003 ?x243 ?x1592 ?x20757)))
 (= ?x292 6))))))))))))))))))))))
(assert
 (= s0 0))
(assert
 (= s1 0))
(assert
 (= s2 0))
(assert
 (= s3 0))
(assert
 (= s4 0))
(assert
 (= s5 0))
(check-sat)
