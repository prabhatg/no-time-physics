; T11 supplemental algebra, applied separately at each probe frequency.
; Any nondegenerate two-point mixture of distinct unit-circle readings
; has squared radius less than one. Ask for a violating mixture.
(set-logic QF_NRA)
(declare-const x1 Real)
(declare-const y1 Real)
(declare-const x2 Real)
(declare-const y2 Real)
(declare-const w Real)
(assert (= (+ (* x1 x1) (* y1 y1)) 1))
(assert (= (+ (* x2 x2) (* y2 y2)) 1))
(assert (or (distinct x1 x2) (distinct y1 y2)))
(assert (and (< 0 w) (< w 1)))
(define-fun x () Real (+ (* w x1) (* (- 1 w) x2)))
(define-fun y () Real (+ (* w y1) (* (- 1 w) y2)))
(assert (>= (+ (* x x) (* y y)) 1))
(check-sat)
