; benchmark generated from python API
(set-info :status unknown)
(declare-fun A () Real)
(declare-fun B () Real)
(declare-fun P () Real)
(declare-fun Q () Real)
(declare-fun R () Real)
(assert
 (let (($x84 (<= A 4002.0)))
 (let (($x128 (>= A 3998.0)))
 (and $x128 $x84))))
(assert
 (let (($x62 (<= B 2002.0)))
 (let (($x45 (>= B 1998.0)))
 (and $x45 $x62))))
(assert
 (let (($x116 (<= P 4252.0)))
 (let (($x111 (>= P 4248.0)))
 (and $x111 $x116))))
(assert
 (let (($x38 (<= Q 5002.0)))
 (let (($x31 (>= Q 4998.0)))
 (and $x31 $x38))))
(assert
 (let (($x46 (<= R 4502.0)))
 (let (($x48 (>= R 4498.0)))
 (and $x48 $x46))))
(assert
 (let (($x56 (>= Q 6000.0)))
(or (>= B A) (>= A P) (>= P R) (>= R Q) $x56)))
(check-sat)
