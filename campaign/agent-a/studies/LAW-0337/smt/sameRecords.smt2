; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun s () Real)
(declare-fun r () Real)
(declare-fun p () Real)
(assert
 (> t 0.0))
(assert
 (> s 0.0))
(assert
 (= (* t s) 1.0))
(assert
 (and (distinct t 1.0) true))
(assert
 (> r 0.0))
(assert
 (> p 0.0))
(assert
 (let ((?x53 (* r (^ p 4.0))))
(= (* (* r (^ t 4.0)) (^ (* p s) 4.0)) ?x53)))
(check-sat)
