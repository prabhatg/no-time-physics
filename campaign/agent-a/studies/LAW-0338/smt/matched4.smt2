; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Int)
(declare-fun i () Int)
(declare-fun h () Int)
(declare-fun l () Int)
(declare-fun j () Int)
(assert
 (or (and (= h 0) (= i 123) (= k 2805)) (and (= h 1) (= i 132) (= k 3177)) (and (= h 2) (= i 213) (= k 2205)) (and (= h 3) (= i 231) (= k 3181)) (and (= h 4) (= i 321) (= k 2673)) (and (= h 5) (= i 1023) (= k 3177)) (and (= h 6) (= i 1032) (= k 1377)) (and (= h 7) (= i 1203) (= k 3181)) (and (= h 8) (= i 1302) (= k 2929)) (and (= h 9) (= i 2103) (= k 2673))))
(assert
 (or (and (= h 0) (= j 123) (= l 2805)) (and (= h 1) (= j 132) (= l 3177)) (and (= h 2) (= j 213) (= l 2205)) (and (= h 3) (= j 231) (= l 3181)) (and (= h 4) (= j 321) (= l 2673)) (and (= h 5) (= j 1023) (= l 3177)) (and (= h 6) (= j 1032) (= l 1377)) (and (= h 7) (= j 1203) (= l 3181)) (and (= h 8) (= j 1302) (= l 2929)) (and (= h 9) (= j 2103) (= l 2673))))
(assert
 (< k l))
(check-sat)
