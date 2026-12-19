; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun w () Real)
(declare-fun t () Real)
(assert
 (= v 1.0))
(assert
 (= w 8.0))
(assert
 (= t 8.0))
(assert
 (let ((?x78 (* t v)))
(= ?x78 w)))
(check-sat)
