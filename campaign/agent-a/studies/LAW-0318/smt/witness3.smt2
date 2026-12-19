; benchmark generated from python API
(set-info :status unknown)
(declare-fun w2 () Bool)
(declare-fun w0 () Bool)
(declare-fun w1 () Bool)
(assert
 (let (($x87 (not w2)))
(let (($x41 (and w1 w0 $x87)))
(let (($x106 (and w0 w1 $x87)))
(and (distinct $x106 $x41) true)))))
(check-sat)
