; These are algebraic implications, independent of any route or scored readings.
(set-logic QF_NRA)
(declare-const x Real) (declare-const y Real) ; source x + i y
(declare-const a Real) (declare-const b Real) ; probe  a + i b
(define-fun norm2 ((u Real) (v Real)) Real (+ (* u u) (* v v)))
(define-fun q () Real (* (- 2) (- (* b x) (* a y))))
(define-fun coherenceX () Real (* 2 (+ (* x a) (* y b))))
(define-fun twice_qplus () Real (norm2 (- x b) (+ y a)))
(define-fun twice_qminus () Real (norm2 (+ x b) (- y a)))
(define-fun twice_xplus () Real (norm2 (+ x a) (+ y b)))
(define-fun twice_xminus () Real (norm2 (- x a) (- y b)))
(define-fun in_pair () Real (+ (norm2 x y) (norm2 a b)))

(echo "orthogonal_phase_has_zero_real_coherence")
(push)
; Opposite parity at the *same* receiver cell: (real S, imaginary probe) or vice versa.
(assert (or (and (= y 0) (= a 0)) (and (= x 0) (= b 0))))
(assert (distinct coherenceX 0))
(check-sat)
(pop)

(echo "phase_analyzer_outcome_masses")
(push)
(assert (or (distinct twice_qplus (+ in_pair q))
            (distinct twice_qminus (- in_pair q))
            (distinct twice_xplus (+ in_pair coherenceX))
            (distinct twice_xminus (- in_pair coherenceX))))
(check-sat)
(pop)

(echo "equal_signed_channel_still_exposes_spectator")
(push)
; At equal q, unequal spectator masses imply different p_+ and p_-, even if p_A matches.
(declare-const pb1 Real) (declare-const pb2 Real)
(declare-const qa Real)
(define-fun twice_plus ((pb Real)) Real (+ (- 1 pb) qa))
(define-fun twice_minus ((pb Real)) Real (- (- 1 pb) qa))
(assert (distinct pb1 pb2))
(assert (or (= (twice_plus pb1) (twice_plus pb2))
            (= (twice_minus pb1) (twice_minus pb2))))
(check-sat)
(pop)
