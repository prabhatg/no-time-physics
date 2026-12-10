; Exact real amplitudes. All unsat queries negate the stated claim.
(set-logic QF_NRA)
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(declare-const d Real)
(define-fun sq ((x Real)) Real (* x x))
(define-fun h () Real (/ (+ a b c d) 2))
; 1. The four-port star preserves squared norm.
(push)
(assert (distinct (+ (sq (- h a)) (sq (- h b)) (sq (- h c)) (sq (- h d)))
                  (+ (sq a) (sq b) (sq c) (sq d))))
(check-sat)
(pop)

; Coordinates (p, q) with q = bound amplitude / sqrt(3).
(declare-const p Real)
(declare-const q Real)
(define-fun xp ((x Real) (y Real)) Real (/ (- x (* 3 y)) 2))
(define-fun xq ((x Real) (y Real)) Real (/ (+ x y) 2))
(define-fun op ((x Real) (y Real)) Real (/ (+ x (* 3 y)) 2))
(define-fun oq ((x Real) (y Real)) Real (/ (- x y) 2))
(define-fun norm ((x Real) (y Real)) Real (+ (sq x) (* 3 (sq y))))
; 2. Both restricted maps preserve the weighted probability.
(push)
(assert (or (distinct (norm (xp p q) (xq p q)) (norm p q))
            (distinct (norm (op p q) (oq p q)) (norm p q))))
(check-sat)
(pop)

(define-fun p1 () Real (xp p q))
(define-fun q1 () Real (xq p q))
(define-fun p2 () Real (xp p1 q1))
(define-fun q2 () Real (xq p1 q1))
; 3. Three crossings reverse the sign of each amplitude.
(push)
(assert (or (distinct (xp p2 q2) (- p)) (distinct (xq p2 q2) (- q))))
(check-sat)
(pop)
; 4. Changing only the middle rail connection gives X O X = O.
(push)
(assert (or (distinct (xp (op p1 q1) (oq p1 q1)) (op p q))
            (distinct (xq (op p1 q1) (oq p1 q1)) (oq p q))))
(check-sat)
(pop)

; 5. A matched direction removes any common rotation from the dot product.
(declare-const u Real)
(define-fun matchdot ((x Real) (y Real)) Real (+ (* u c x) (* u d y)))
(assert (= (+ (sq c) (sq d)) 1))
(push)
(assert (distinct (matchdot c d) u))
(check-sat)
(pop)
; 6. A private half-turn in either direction reverses the fitted sign.
(push)
(assert (distinct (matchdot (- c) (- d)) (- u)))
(check-sat)
(pop)
; 7. Positive underlying response and a flipped private reference
; can give exactly the negative response of the matched test.
(push)
(assert (= u (/ 3 5)))
(assert (= c (/ 3 5)))
(assert (= d (/ 4 5)))
(assert (= (matchdot (- c) (- d)) (/ (- 3) 5)))
(check-sat)
(pop)
