; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> z 0.0))
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (let ((?x42 (/ (+ a b) z)))
(and (distinct ?x42 (+ (/ a z) (/ b z))) true)))
(check-sat)
