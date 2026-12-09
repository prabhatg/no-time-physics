(set-logic QF_LRA)
(declare-fun estimate () Real)
; The early and late protocols have the same sum of three proper dwell
; intervals, the same return null coordinate and different displacements.
(push)
(assert (not (and
  (= (+ (/ 1 10) (/ 9 5) (/ 1 10)) (+ (/ 9 10) (/ 1 5) (/ 9 10)) 2)
  (= (+ (/ 1 10) (* (/ 3 2) (/ 9 5)) (* 2 (/ 1 10))) 3)
  (= (+ (/ 9 10) (* (/ 3 2) (/ 1 5)) (* 2 (/ 9 10))) 3)
  (= (+ (* (/ 5 12) (/ 9 5)) (* (/ 3 4) (/ 1 10))) (/ 33 40))
  (= (+ (* (/ 5 12) (/ 1 5)) (* (/ 3 4) (/ 9 10))) (/ 91 120)))))
(check-sat)
(pop)
; No single terminal-only estimate gets both within the strict half-gap.
(assert (< (- (/ 33 40) (/ 1 30)) estimate (+ (/ 33 40) (/ 1 30))))
(assert (< (- (/ 91 120) (/ 1 30)) estimate (+ (/ 91 120) (/ 1 30))))
(check-sat)
