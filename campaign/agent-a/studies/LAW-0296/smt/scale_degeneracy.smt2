; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun t () Real)
(declare-fun r () Real)
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (= t 1.0))
(assert
 (> r 0.0))
(assert
 (let ((?x100 (* r (^ b 4.0))))
 (let ((?x33 (* t (^ a 4.0))))
 (= ?x33 ?x100))))
(assert
 (and (distinct t r) true))
(check-sat)
