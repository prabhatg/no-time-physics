; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (let ((?x143 (^ b 11.0)))
 (let ((?x89 (^ a 11.0)))
 (= ?x89 ?x143))))
(assert
 (and (distinct a b) true))
(check-sat)
