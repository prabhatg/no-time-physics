(set-logic QF_LRA)
(declare-const e Real)
(declare-const j Real)
(declare-const bias Real)
(declare-const distortion Real)
(define-fun plus () Real (+ (* 3 e) (* -18 j)))
(define-fun minus () Real (+ (* 3 e) (* 18 j)))

; A simultaneous single-ray null needs a vanishing torque.
(push)
(assert (distinct j 0))
(assert (= plus 0))
(assert (= minus 0))
(check-sat)
(pop)

; A shared reference shift cannot erase the reciprocal torque contrast.
(push)
(assert (distinct j 0))
(assert (= (+ plus bias) (+ minus bias)))
(check-sat)
(pop)

; Direction-dependent shifts can erase the reciprocal contrast.
(push)
(assert (= j 6))
(assert (= e 36))
(assert (= (+ plus distortion) (- minus distortion)))
(check-sat)
(pop)
