; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Real)
(declare-fun k () Real)
(assert
 (> n 1.0))
(assert
 (= (* (* 4.0 (- (* 2.0 n) 1.0)) k) n))
(assert
 (let (($x188 (= k (- 4.0))))
(let (($x207 (= k (- 3.0))))
(or $x207 $x188))))
(check-sat)
