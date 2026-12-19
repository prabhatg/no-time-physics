; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(declare-fun i () Int)
(declare-fun dq () Int)
(assert
 (let ((?x40 (+ i j)))
(and (distinct (+ (+ (- i dq) j) dq) ?x40) true)))
(check-sat)
