; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun p () Real)
(assert
 (= (- b a) n))
(assert
 (and (distinct (- (+ b (- p n)) a) p) true))
(check-sat)
