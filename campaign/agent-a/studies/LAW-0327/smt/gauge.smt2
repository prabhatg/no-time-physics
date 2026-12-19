; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun s () Real)
(declare-fun g () Real)
(declare-fun x () Real)
(assert
 (> r 0.0))
(assert
 (> s 0.0))
(assert
 (> g 0.0))
(assert
 (let ((?x237 (* r g)))
 (= (* x (* s g)) ?x237)))
(assert
 (let ((?x215 (* x s)))
(and (distinct ?x215 r) true)))
(check-sat)
