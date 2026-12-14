(set-logic QF_NRA)
(declare-const x Real)
(declare-const y Real)
(define-fun c () Real (/ 4.0 5.0))
(define-fun s () Real (/ 3.0 5.0))
(define-fun f () Real (/ 3.0 5.0))
(define-fun g () Real (/ 4.0 5.0))
(define-fun xp () Real (- (* c x) (* s y)))
(define-fun yp () Real (+ (* s x) (* c y)))

; No violation of the local norm for arbitrary real amplitudes.
(push)
(assert (distinct (+ (* xp xp) (* yp yp)) (+ (* x x) (* y y))))
(check-sat)
(pop)

; Same mode, opposite command: identity for arbitrary local state.
(push)
(assert (or (distinct (+ (* c xp) (* s yp)) x)
            (distinct (- (* c yp) (* s xp)) y)))
(check-sat)
(pop)

; Fresh versus reused inverses at the same pulse count have disjoint bands.
(push)
(define-fun freshSurvival () Real (* c c c c))
(assert (<= (- 1 freshSurvival) (/ 2.0 100.0)))
(check-sat)
(pop)

; Swapping the middle two operations on the shared target changes survival.
(push)
(define-fun crossedAmp () Real (+ (* c c f f) (* s s f) (* g g c)))
(assert (= crossedAmp (/ 599.0 625.0)))
(assert (distinct (* crossedAmp crossedAmp) 1))
(check-sat)
(pop)

; Logged identities stay fixed while the off-meter physical mode is aliased.
(push)
(declare-const visibleTag1 Int)
(declare-const visibleTag2 Int)
(declare-const hiddenMode1 Int)
(declare-const hiddenMode2 Int)
(assert (distinct visibleTag1 visibleTag2))
(assert (= hiddenMode1 hiddenMode2))
(assert (> (- 1 (* c c c c)) (/ 2.0 100.0)))
(check-sat)
(pop)
