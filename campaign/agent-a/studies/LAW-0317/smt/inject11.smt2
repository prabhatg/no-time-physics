; benchmark generated from python API
(set-info :status unknown)
(declare-fun t1 () Int)
(declare-fun t0 () Int)
(assert
 (and (distinct t0 t1) true))
(assert
 (let (($x1162 (>= t0 0)))
 (and $x1162 (< t0 2))))
(assert
 (let (($x659 (>= t1 0)))
(and $x659 (< t1 2))))
(check-sat)
