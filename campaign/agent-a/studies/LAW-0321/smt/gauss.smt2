; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Int)
(declare-fun n () Int)
(declare-fun j () Int)
(declare-fun i () Int)
(declare-fun z () Int)
(assert
 (let ((?x19 (- n m)))
 (let ((?x21 (- i j)))
 (= ?x21 ?x19))))
(assert
 (or (and (distinct (- (+ i z) j) (+ (- n m) z)) true) (and (distinct (- (- i j) z) (- (- n m) z)) true)))
(check-sat)
