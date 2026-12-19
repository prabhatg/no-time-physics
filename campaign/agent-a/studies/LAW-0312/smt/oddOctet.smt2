; benchmark generated from python API
(set-info :status unknown)
(declare-fun l () Int)
(declare-fun j () Int)
(declare-fun i () Int)
(declare-fun N () Int)
(assert
 (and (distinct i j l) true))
(assert
 (let (($x99 (<= i 2)))
 (let (($x102 (>= i 0)))
 (and $x102 $x99 (= (mod (- N i) 2) 0)))))
(assert
 (let (($x36 (<= j 2)))
 (let (($x208 (>= j 0)))
 (and $x208 $x36 (= (mod (- N j) 2) 0)))))
(assert
 (let (($x151 (<= l 2)))
(let (($x74 (>= l 0)))
(and $x74 $x151 (= (mod (- N l) 2) 0)))))
(check-sat)
