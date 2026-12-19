; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun c () Real)
(declare-fun v () Real)
(declare-fun a () Real)
(assert
 (= c u))
(assert
 (= (+ a c) v))
(assert
 (or (and (distinct a (- v u)) true) (and (distinct (- c a) (- (* 2.0 u) v)) true)))
(check-sat)
