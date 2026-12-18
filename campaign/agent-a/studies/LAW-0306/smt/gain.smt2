; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(declare-fun b () Int)
(declare-fun r () Int)
(assert
 (>= n (- 3)))
(assert
 (<= n 3))
(assert
 (= b (- 9 (* n n))))
(assert
 (= r (+ n 1)))
(assert
 (>= b (+ (* 2 n) 1)))
(assert
 (let ((?x63 (* r r)))
(> ?x63 9)))
(check-sat)
