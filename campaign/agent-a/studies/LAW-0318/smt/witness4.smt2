; benchmark generated from python API
(set-info :status unknown)
(declare-fun w3 () Bool)
(declare-fun w2 () Bool)
(declare-fun w0 () Bool)
(declare-fun w1 () Bool)
(assert
 (let (($x97 (not w3)))
(let (($x135 (not w2)))
(let (($x134 (and w1 w0 $x135 $x97)))
(let (($x133 (and w0 w1 $x135 $x97)))
(and (distinct $x133 $x134) true))))))
(check-sat)
