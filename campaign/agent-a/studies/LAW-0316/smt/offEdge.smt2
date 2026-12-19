; benchmark generated from python API
(set-info :status unknown)
(declare-fun dq () Int)
(declare-fun o () Int)
(declare-fun i () Int)
(declare-fun ii () Int)
(declare-fun j () Int)
(declare-fun jj () Int)
(assert
 (let ((?x56 (ite (= o 2) dq 0)))
 (= ii (+ (- i (ite (= o 1) dq 0)) ?x56))))
(assert
 (let ((?x56 (ite (= o 2) dq 0)))
 (= jj (+ (- j (ite (= o 1) dq 0)) ?x56))))
(assert
 (and (distinct (- ii jj) (- i j)) true))
(check-sat)
