; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun q () Real)
(declare-fun p () Real)
(assert
 (= x y))
(assert
 (= p q))
(assert
 (and (distinct (- x y) (- p q)) true))
(check-sat)
