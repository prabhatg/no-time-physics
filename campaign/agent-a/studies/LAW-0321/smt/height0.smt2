; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(declare-fun i () Int)
(declare-fun l () Int)
(declare-fun k () Int)
(assert
 (and (>= (- i j) 0) (<= (- i j) 1)))
(assert
 (and (>= (- k l) 0) (<= (- k l) 1)))
(assert
 (let (($x31 (and (>= (- (ite (> i k) i k) (ite (> j l) j l)) 0) (<= (- (ite (> i k) i k) (ite (> j l) j l)) 1))))
(let (($x102 (and (>= (- (ite (< i k) i k) (ite (< j l) j l)) 0) (<= (- (ite (< i k) i k) (ite (< j l) j l)) 1))))
(or (not $x102) (not $x31)))))
(check-sat)
