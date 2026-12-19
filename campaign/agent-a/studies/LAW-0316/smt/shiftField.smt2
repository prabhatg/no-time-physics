; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun flux () Int)
(declare-fun j () Int)
(assert
 (let ((?x61 (+ flux i)))
(and (distinct (+ (- ?x61 j) j) ?x61) true)))
(check-sat)
