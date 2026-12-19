; benchmark generated from python API
(set-info :status unknown)
(declare-fun w0 () Bool)
(declare-fun w1 () Bool)
(assert
 (let (($x32 (and w1 w0)))
(let (($x41 (and w0 w1)))
(and (distinct $x41 $x32) true))))
(check-sat)
