; benchmark generated from python API
(set-info :status unknown)
(declare-fun spin () Int)
(declare-fun source () Int)
(declare-fun line () Int)
(assert
 (= spin 1))
(assert
 (= source spin))
(assert
 (= line 0))
(assert
 (let ((?x669 (+ source spin)))
 (let (($x2625 (>= ?x669 0)))
 (let (($x818 (>= spin 0)))
 (let (($x515 (>= source 0)))
 (and $x515 $x818 true $x2625 (>= (+ source 0) spin) (>= (+ spin 0) source) (= (mod (+ ?x669 0) 2) 0)))))))
(assert
 (let (($x481 (>= line 0)))
(and $x481 true $x481 (>= (+ line 0) line) (>= (+ line line) 0) (>= (+ 0 line) line) (= (mod (+ (+ line 0) line) 2) 0))))
(check-sat)
