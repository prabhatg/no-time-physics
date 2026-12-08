; For arbitrary real homogeneous signal and phase-even offset C,
; the midpoint of opposite-phase calibration readings recovers C.
(set-logic QF_LRA)
(declare-const C Real)
(declare-const V Real)
(declare-const X Real)
(define-fun plus () Real (+ C V))
(define-fun minus () Real (- C V))
(assert (distinct (- (+ C X) (/ (+ plus minus) 2)) X))
(check-sat)
