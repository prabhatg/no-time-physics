; A complex 2x2 unitary U. Row-1 and column-1 norms are each one.
; a=U11, b=U12, c=U21, each split into real and imaginary parts.
; Stack reversal transposes U when every slab propagator is symmetric.
(set-logic QF_NRA)
(declare-const ar Real)
(declare-const ai Real)
(declare-const br Real)
(declare-const bi Real)
(declare-const cr Real)
(declare-const ci Real)
(define-fun na () Real (+ (* ar ar) (* ai ai)))
(define-fun nb () Real (+ (* br br) (* bi bi)))
(define-fun nc () Real (+ (* cr cr) (* ci ci)))
(assert (= (+ na nb) 1))
(assert (= (+ na nc) 1))
(assert (not (= nb nc)))
(check-sat)
