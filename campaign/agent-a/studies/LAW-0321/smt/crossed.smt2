; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(declare-fun i () Int)
(declare-fun l () Int)
(declare-fun k () Int)
(assert
 (< i j))
(assert
 (< k l))
(assert
 (<= (ite (> (- i l) 0) (- i l) (- (- i l))) 1))
(assert
 (<= (ite (> (- j k) 0) (- j k) (- (- j k))) 1))
(assert
 (or (and (distinct i k) true) (and (distinct j l) true) (and (distinct j (+ i 1)) true)))
(check-sat)
