; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(declare-fun l () Int)
(declare-fun n () Int)
(declare-fun o () Int)
(assert
 (let (($x48 (>= i 0)))
 (and $x48 (< i 2))))
(assert
 (let (($x61 (>= j 0)))
 (and $x61 (< j 2))))
(assert
 (let (($x64 (>= l 0)))
 (and $x64 (< l 2))))
(assert
 (let (($x94 (>= n 0)))
 (and $x94 (< n 2))))
(assert
 (let (($x87 (>= o 0)))
 (and $x87 (< o 2))))
(assert
 (and (distinct i j) true))
(assert
 (and (distinct j l) true))
(assert
 (and (distinct l n) true))
(assert
 (and (distinct n o) true))
(assert
 (and (distinct o i) true))
(check-sat)
