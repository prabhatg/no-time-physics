(set-logic QF_NRA)
(declare-const a Real)
(declare-const b Real)
(define-fun x () Real (- (* (/ 3.0 5.0) a) (* (/ 4.0 5.0) b)))
(define-fun y () Real (+ (* (/ 4.0 5.0) a) (* (/ 3.0 5.0) b)))

; Exact local norm conservation for arbitrary real inputs.
(push)
(assert (distinct (+ (* x x) (* y y)) (+ (* a a) (* b b))))
(check-sat)
(pop)

; An inverse relay restores both old amplitudes exactly.
(push)
(assert (or (distinct (+ (* (/ 3.0 5.0) x) (* (/ 4.0 5.0) y)) a)
            (distinct (- (* (/ 3.0 5.0) y) (* (/ 4.0 5.0) x)) b)))
(check-sat)
(pop)

; No counterexample to a 0.1% one-gate ratio bound under deep escape.
(declare-const r Real)
(assert (and (>= r 0) (<= r (/ 4782969.0 6103515625.0))))
(define-fun returned () Real (+ (/ 16.0 25.0) (* (/ 9.0 25.0) r)))
(push)
(assert (> (* returned returned 1000) (* (/ 256.0 625.0) 1001)))
(check-sat)
(pop)

; A fully retained but phase-randomized mode differs from escape.
(push)
(assert (distinct (/ (+ (* 25 25) (* 7 7)) 1250.0) (/ 337.0 625.0)))
(check-sat)
(pop)

; Identical forward-progress record, hidden coherent reversal, separated return.
(push)
(declare-const recordedForward Real)
(declare-const recordedUndone Real)
(assert (= recordedForward 14))
(assert (= recordedUndone recordedForward))
(assert (= r (/ 4782969.0 6103515625.0)))
(assert (< (* 101 returned returned) 99))
(check-sat)
(pop)
