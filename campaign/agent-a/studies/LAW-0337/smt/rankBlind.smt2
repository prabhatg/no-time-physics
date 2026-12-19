; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun c () Real)
(assert
 (> t 1.0))
(assert
 (< a b))
(assert
 (< b c))
(assert
 (let ((?x205 (* t b)))
 (let ((?x155 (* t a)))
 (< ?x155 ?x205))))
(assert
 (let ((?x205 (* t b)))
 (< ?x205 (* t c))))
(assert
 (let ((?x81 (- b a)))
(and (distinct ?x81 (* t ?x81)) true)))
(check-sat)
