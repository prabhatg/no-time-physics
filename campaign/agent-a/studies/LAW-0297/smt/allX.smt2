; benchmark generated from python API
(set-info :status unknown)
(assert
 (or (and (distinct (mod (- (* 5 1) 2) 12) 3) true) (and (distinct (mod (- (* 5 (- 1)) (- 8)) 12) 3) true) (and (distinct (mod (- (* 5 (- 1)) 4) 12) 3) true) (and (distinct (mod (- (* 5 (- 3)) (- 6)) 12) 3) true) (and (distinct (mod (- (* 5 3) 12) 12) 3) true) (and (distinct (mod (- (* 5 3) 0) 12) 3) true)))
(check-sat)
