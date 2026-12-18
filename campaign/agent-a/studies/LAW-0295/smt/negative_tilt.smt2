; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun w () Real)
(assert
 (= r (- (/ 1.0 4.0))))
(assert
 (= w 6.0))
(assert
 (let ((?x55 (* r w)))
(let ((?x63 (+ 1.0 ?x55)))
(< ?x63 0.0))))
(check-sat)
