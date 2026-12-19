; benchmark generated from python API
(set-info :status unknown)
(declare-fun t9 () Int)
(declare-fun t8 () Int)
(declare-fun t7 () Int)
(declare-fun t6 () Int)
(declare-fun t5 () Int)
(declare-fun t4 () Int)
(declare-fun t3 () Int)
(declare-fun t2 () Int)
(declare-fun t1 () Int)
(declare-fun t0 () Int)
(assert
 (and (distinct t0 t1 t2 t3 t4 t5 t6 t7 t8 t9) true))
(assert
 (let (($x61 (>= t0 0)))
 (and $x61 (< t0 6))))
(assert
 (let (($x138 (>= t1 0)))
 (and $x138 (< t1 6))))
(assert
 (let (($x2438 (>= t2 0)))
 (and $x2438 (< t2 6))))
(assert
 (let (($x2429 (>= t3 0)))
 (and $x2429 (< t3 6))))
(assert
 (let (($x58 (>= t4 0)))
 (and $x58 (< t4 6))))
(assert
 (let (($x341 (>= t5 0)))
 (and $x341 (< t5 6))))
(assert
 (let (($x2336 (>= t6 0)))
 (and $x2336 (< t6 6))))
(assert
 (let (($x2369 (>= t7 0)))
 (and $x2369 (< t7 6))))
(assert
 (let (($x2357 (>= t8 0)))
 (and $x2357 (< t8 6))))
(assert
 (let (($x94 (>= t9 0)))
(and $x94 (< t9 6))))
(check-sat)
