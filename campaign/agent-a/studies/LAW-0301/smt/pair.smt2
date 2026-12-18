; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (let ((?x100 (* a 10000000000.0)))
 (>= ?x100 25703380.0)))
(assert
 (>= (* b 10000000000.0) 42561190.0))
(assert
 (let ((?x100 (* a 10000000000.0)))
 (<= ?x100 30684208.0)))
(assert
 (let (($x32 (<= a 0.0)))
(or $x32 (<= b a))))
(check-sat)
