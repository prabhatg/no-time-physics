; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(declare-fun i () Int)
(declare-fun l () Int)
(declare-fun k () Int)
(assert
 (and (>= (- i j) (- 1)) (<= (- i j) 0)))
(assert
 (and (>= (- k l) (- 1)) (<= (- k l) 0)))
(assert
 (let (($x121 (and (>= (- (ite (> i k) i k) (ite (> j l) j l)) (- 1)) (<= (- (ite (> i k) i k) (ite (> j l) j l)) 0))))
(let (($x53 (and (>= (- (ite (< i k) i k) (ite (< j l) j l)) (- 1)) (<= (- (ite (< i k) i k) (ite (< j l) j l)) 0))))
(or (not $x53) (not $x121)))))
(check-sat)
