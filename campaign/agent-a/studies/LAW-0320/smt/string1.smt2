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
 (let (($x1851 (>= line 0)))
 (let (($x291 (>= spin 0)))
 (let (($x698 (>= source 0)))
 (and $x698 $x291 $x1851 (>= (+ source spin) line) (>= (+ source line) spin) (>= (+ spin line) source) (= (mod (+ (+ source spin) line) 2) 0))))))
(assert
 (let (($x291 (>= spin 0)))
(and $x291 true $x291 (>= (+ spin 0) spin) (>= (+ spin spin) 0) (>= (+ 0 spin) spin) (= (mod (+ (+ spin 0) spin) 2) 0))))
(check-sat)
