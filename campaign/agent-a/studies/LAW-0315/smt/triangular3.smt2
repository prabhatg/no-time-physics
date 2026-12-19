; benchmark generated from python API
(set-info :status unknown)
(declare-fun h0_2 () Real)
(declare-fun h1_2 () Real)
(declare-fun h0_1 () Real)
(assert
 (let ((?x103 (* (- 1.0) (* h0_2 1.0 0.0))))
(let ((?x99 (* 1.0 (* h0_2 0.0 0.0))))
(let ((?x27 (* 1.0 (* h0_1 h1_2 0.0))))
(let ((?x55 (* (- 1.0) (* h0_1 0.0 1.0))))
(let ((?x98 (* (- 1.0) (* 1.0 h1_2 0.0))))
(and (distinct (+ 1.0 ?x98 ?x55 ?x27 ?x99 ?x103) 1.0) true)))))))
(check-sat)
