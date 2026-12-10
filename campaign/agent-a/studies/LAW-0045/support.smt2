; LAW-0045. Probabilities conditional on one admitted, full-load specimen.
; Given the post-classifier spin responses and visibility law, test the
; risk estimator. Redistribution of labels must not alter the quantum state.
(set-logic QF_NRA)
(declare-const U Real)
(declare-const V Real)
(declare-const vis Real)
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(assert (and (<= 0 U) (<= 0 V) (<= (+ U V) 1)))
(define-fun prob ((q Real)) Bool (and (<= 0 q) (<= q 1)))
(assert (and (prob vis) (prob a) (prob b) (prob c)))
(define-fun h0 () Real (/ (+ (* 12 U) (* 9 V)) 160))
(define-fun j0 () Real (/ (+ (* 6 U) (* 9 V)) 1280))
(define-fun f0 () Real (/ (* 18 V) 160))
(define-fun jv () Real (+ (* vis j0) (* (- 1 vis) (/ h0 4))))
; c is the retention of the damage label, a and b the two other labels.
(define-fun num ((g Real)) Real
  (- (* 32 g jv) (* (- 8 (* 6 vis)) g h0)))
(define-fun wrong ((x Real) (y Real)) Real (* (/ (+ x y) 2) f0))
; 1. Pristine identity
(push)
(assert (distinct (- (* 32 j0) (* 2 h0)) f0))
(check-sat)
(pop)
; 2. Calibrated quantity estimates D retention times the unfiltered error.
(push)
(assert (distinct (num c) (* vis c f0)))
(check-sat)
(pop)
; 3. Necessary and sufficient condition for exactness under positive visibility.
(push)
(assert (> vis 0))
(assert (xor (= (num c) (* vis (wrong a b))) (or (= V 0) (= (* 2 c) (+ a b)))))
(check-sat)
(pop)
; 4. Uniform private cyclic assignment to physical lines.
(define-fun m ((x Real) (y Real) (z Real)) Real (/ (+ x y z) 3))
(push)
(assert (> vis 0))
(assert (distinct (num (m c a b)) (* vis (wrong (m a b c) (m b c a)))))
(check-sat)
(pop)
; 5. A loss keyed to decoded label, not to wire, survives cyclic reassignment.
;    D passes with probability 2/3, both I and S with probability 1/5.
(push)
(assert (and (= vis 1) (= U 0) (= V (/ 1 2))
             (= a (/ 1 5)) (= b (/ 1 5)) (= c (/ 2 3))
             (= (num (m c c c)) (/ 3 80))
             (= (wrong (m a a a) (m b b b)) (/ 9 800))))
(check-sat)
(pop)
; 6. With the same rates keyed only to wiring, cyclic assignment repairs the bias.
(push)
(assert (and (= vis 1) (= U 0) (= V (/ 1 2))
             (= a (/ 1 5)) (= b (/ 1 5)) (= c (/ 2 3))
             (= (num (m c a b)) (/ 1 50))
             (= (wrong (m a b c) (m b c a)) (/ 1 50))))
(check-sat)
(pop)
; 7. No nonzero estimator numerator at zero visibility.
(push)
(assert (and (= vis 0) (distinct (num c) 0)))
(check-sat)
(pop)
; 8. At zero visibility the same damage and coincidence rates and the same
;    retained I,S rates can hide different actual wrong masses. Uniform
;    but unknown retention on each population. I,S populations are equal.
(define-fun same ((u Real) (v Real) (g Real) (r Real)) Bool
  (and (= (* g (+ (* 12 u) (* 9 v))) 4)
       (= (* g (+ (* 12 (/ (- 1 u v) 2)) (* 9 v))) 4)
       (= (* g (+ (* 12 u) (* 9 v)) (/ 1 640)) (/ 1 160))
       (= (* g 18 v) (* 160 r))))
(push)
(assert (and (= vis 0)
             (same (/ 1 3) 0 1 0)
             (same (/ 1 4) (/ 1 4) (/ 16 21) (/ 3 140))))
(check-sat)
(pop)
