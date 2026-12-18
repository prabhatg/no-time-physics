; benchmark generated from python API
(set-info :status unknown)
(declare-fun A () Real)
(declare-fun B () Real)
(declare-fun P () Real)
(declare-fun Q () Real)
(declare-fun R () Real)
(assert
 (let (($x97 (<= A 2002.0)))
 (let (($x34 (>= A 1998.0)))
 (and $x34 $x97))))
(assert
 (let (($x121 (<= B 4002.0)))
 (let (($x126 (>= B 3998.0)))
 (and $x126 $x121))))
(assert
 (let (($x72 (<= P 1982.0)))
 (let (($x73 (>= P 1978.0)))
 (and $x73 $x72))))
(assert
 (let (($x133 (<= Q 3002.0)))
 (let (($x113 (>= Q 2998.0)))
 (and $x113 $x133))))
(assert
 (let (($x127 (<= R 3982.0)))
 (let (($x107 (>= R 3978.0)))
 (and $x107 $x127))))
(assert
 (or (>= (- A P) 40.0) (>= (- B R) 40.0) (<= A P) (<= B R) (<= (- R A) 1000.0) (<= Q A) (>= Q R)))
(check-sat)
