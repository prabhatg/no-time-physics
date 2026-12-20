; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(declare-fun k () Int)
(declare-fun l () Int)
(declare-fun o () Int)
(declare-fun p () Int)
(assert
 (let (($x81 (<= i 1)))
 (let (($x46 (>= i 0)))
 (and $x46 $x81))))
(assert
 (let (($x49 (<= j 1)))
 (let (($x78 (>= j 0)))
 (and $x78 $x49))))
(assert
 (let (($x43 (<= k 1)))
 (let (($x113 (>= k 0)))
 (and $x113 $x43))))
(assert
 (let (($x107 (<= l 1)))
 (let (($x102 (>= l 0)))
 (and $x102 $x107))))
(assert
 (let (($x82 (<= o 1)))
 (let (($x64 (>= o 0)))
 (and $x64 $x82))))
(assert
 (let (($x115 (<= p 1)))
 (let (($x105 (>= p 0)))
 (and $x105 $x115))))
(assert
 (<= (* i l) j))
(assert
 (let ((?x88 (* i o)))
 (<= ?x88 k)))
(assert
 (let ((?x116 (* j p)))
 (<= ?x116 k)))
(assert
 (let ((?x34 (* l p)))
 (<= ?x34 o)))
(assert
 (= k 1))
(assert
 (= (+ (* i o) (* j p)) 2))
(assert
 (and (distinct (+ (* o (- 1 (* l p))) p) (- 2 l)) true))
(check-sat)
