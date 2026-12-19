; benchmark generated from python API
(set-info :status unknown)
(declare-fun t3 () Int)
(declare-fun t2 () Int)
(declare-fun t1 () Int)
(declare-fun t0 () Int)
(assert
 (and (distinct t0 t1 t2 t3) true))
(assert
 (let (($x61 (>= t0 0)))
 (and $x61 (< t0 2))))
(assert
 (let (($x138 (>= t1 0)))
 (and $x138 (< t1 2))))
(assert
 (let (($x2438 (>= t2 0)))
 (and $x2438 (< t2 2))))
(assert
 (let (($x2429 (>= t3 0)))
(and $x2429 (< t3 2))))
(check-sat)
