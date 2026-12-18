; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Int)
(declare-fun l () Int)
(declare-fun j () Int)
(declare-fun i () Int)
(declare-fun h () Int)
(assert
 (= k 1))
(assert
 (= l (- 4)))
(assert
 (= j 2))
(assert
 (= i (- 3)))
(assert
 (= h 6))
(assert
 (let ((?x56 (+ (+ (* (* (* 6 k) k) k) (* (* (* 3 l) l) l)) (* (* (* 3 j) j) j))))
(let (($x69 (and (distinct (+ (+ ?x56 (* (* (* 2 i) i) i)) (* (* h h) h)) 0) true)))
(let ((?x37 (* 2 i)))
(let ((?x29 (+ (+ (+ (+ (* 6 k) (* 3 l)) (* 3 j)) ?x37) h)))
(or (and (distinct (+ (+ (* 2 k) l) j) 0) true) (and (distinct (+ (* 3 k) i) 0) true) (and (distinct ?x29 0) true) $x69))))))
(check-sat)
