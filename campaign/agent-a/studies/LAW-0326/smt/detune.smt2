; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun u () Real)
(assert
 (= t 0.0))
(assert
 (= u (- 1.0)))
(assert
 (= (^ (+ 1.0 (* 2.0 t)) 2.0) (^ (+ 1.0 (* 2.0 u)) 2.0)))
(assert
 (let ((?x101 (+ 1.0 u)))
(let ((?x71 (+ 1.0 t)))
(and (distinct ?x71 ?x101) true))))
(check-sat)
