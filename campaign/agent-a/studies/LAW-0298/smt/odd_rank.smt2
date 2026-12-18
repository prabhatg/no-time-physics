; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(declare-fun a () Int)
(declare-fun b () Int)
(declare-fun r () Int)
(assert
 (> j 0))
(assert
 (let ((?x78 (* 32 j)))
 (= a ?x78)))
(assert
 (= b (* 32 (- j 1))))
(assert
 (<= r b))
(assert
 (< (- a r) 32))
(check-sat)
