(set-logic QF_NRA)
(declare-const z Real)
(declare-const w Real)
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(define-fun q ((x Real) (y Real) (h Real)) Real (+ (* -1 x) (* 2 y) (* 2 h)))

; Three-fold scaled real scattering preserves the norm.
(push)
(assert (distinct (+ (* (q a b c) (q a b c)) (* (q b a c) (q b a c)) (* (q c a b) (q c a b)))
                  (* 9 (+ (* a a) (* b b) (* c c)))))
(check-sat)
(pop)

; It preserves the sum.
(push)
(assert (distinct (+ (q a b c) (q b a c) (q c a b)) (* 3 (+ a b c))))
(check-sat)
(pop)

; Determinant of 3*(stream*mixer - identity) for reciprocal Fourier multipliers.
(push)
(assert (= (* z w) 1))
(assert (distinct (+ (* (+ (- z) -3) 12)
                     (* 24 z w)
                     (* 2 z (+ (* 6 w) 6))) 0))
(check-sat)
(pop)
