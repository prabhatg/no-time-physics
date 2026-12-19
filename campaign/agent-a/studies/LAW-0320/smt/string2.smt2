; benchmark generated from python API
(set-info :status unknown)
(declare-fun spin () Int)
(declare-fun source () Int)
(declare-fun line () Int)
(assert
 (= spin 2))
(assert
 (= source spin))
(assert
 (= line 0))
(assert
 (let (($x1479 (>= line 0)))
 (let (($x809 (>= spin 0)))
 (let (($x840 (>= source 0)))
 (and $x840 $x809 $x1479 (>= (+ source spin) line) (>= (+ source line) spin) (>= (+ spin line) source) (= (mod (+ (+ source spin) line) 2) 0))))))
(assert
 (let (($x809 (>= spin 0)))
(and $x809 true $x809 (>= (+ spin 0) spin) (>= (+ spin spin) 0) (>= (+ 0 spin) spin) (= (mod (+ (+ spin 0) spin) 2) 0))))
(check-sat)
