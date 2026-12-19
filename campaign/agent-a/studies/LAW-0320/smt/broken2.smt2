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
 (let ((?x1554 (+ source spin)))
 (let (($x78 (>= ?x1554 0)))
 (let (($x998 (>= spin 0)))
 (let (($x1349 (>= source 0)))
 (and $x1349 $x998 true $x78 (>= (+ source 0) spin) (>= (+ spin 0) source) (= (mod (+ ?x1554 0) 2) 0)))))))
(assert
 (let (($x1383 (>= line 0)))
(and $x1383 true $x1383 (>= (+ line 0) line) (>= (+ line line) 0) (>= (+ 0 line) line) (= (mod (+ (+ line 0) line) 2) 0))))
(check-sat)
