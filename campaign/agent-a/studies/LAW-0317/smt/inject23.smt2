; benchmark generated from python API
(set-info :status unknown)
(declare-fun t5 () Int)
(declare-fun t4 () Int)
(declare-fun t3 () Int)
(declare-fun t2 () Int)
(declare-fun t1 () Int)
(declare-fun t0 () Int)
(assert
 (and (distinct t0 t1 t2 t3 t4 t5) true))
(assert
 (let (($x61 (>= t0 0)))
 (and $x61 (< t0 4))))
(assert
 (let (($x138 (>= t1 0)))
 (and $x138 (< t1 4))))
(assert
 (let (($x2438 (>= t2 0)))
 (and $x2438 (< t2 4))))
(assert
 (let (($x2429 (>= t3 0)))
 (and $x2429 (< t3 4))))
(assert
 (let (($x58 (>= t4 0)))
 (and $x58 (< t4 4))))
(assert
 (let (($x341 (>= t5 0)))
(and $x341 (< t5 4))))
(check-sat)
