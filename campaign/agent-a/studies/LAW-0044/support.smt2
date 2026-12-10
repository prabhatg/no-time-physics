; LAW-0044. Normalized probabilities on B admission and full load.
; x and y are substitution probabilities without and with damage.
; C and D are socket-reference singlets before the reader on those arms.
; F and W are false-label probabilities on damage without or with W first.
; J is the joint event of a W singlet followed by a slipped label on damage.
; These are conditional checks on given spin response laws.
(set-logic QF_NRA)
(declare-const x Real)
(declare-const y Real)
(declare-const C Real)
(declare-const D Real)
(declare-const F Real)
(declare-const W Real)
(declare-const J Real)
(assert (and (<= 0 x) (<= x 1) (<= 0 y) (<= y 1)))
(assert (= C (+ (- 1 x) (* (/ 1 4) x))))
(assert (= D (+ (* (/ 1 4) (- 1 y)) (* (/ 1 4) y))))
(assert (= F (* (/ 9 80) y)))
; The exchanged half leaves a singlet on S4 and the presented socket
; whether the original socket or the substitute was routed into W.
(assert (= (* 2 W) (+ F (* (/ 3 40) (- 1 y)) (* (/ 3 40) y))))
(assert (= J (* (/ 9 640) y)))
(define-fun predicted () Real (* (/ 3 20) (- 1 C)))
; Does the transfer prediction fail for equal substitution fractions?
(push)
(assert (and (= x y) (distinct F predicted)))
(check-sat)
(pop)
; Could it succeed for unequal fractions?
(push)
(assert (and (distinct x y) (= F predicted)))
(check-sat)
(pop)
; Full-range counterexamples at a common calibration.
(push)
(assert (and (= C (/ 13 16)) (= D (/ 1 4)) (= F 0)))
(check-sat)
(pop)
(push)
(assert (and (= C (/ 13 16)) (= D (/ 1 4)) (= F (/ 9 80))))
(check-sat)
(pop)
; Any response outside the claimed sharp bounds?
(push)
(assert (or (< F 0) (> F (/ 9 80)) (< W (/ 3 80)) (> W (/ 3 32))))
(check-sat)
(pop)
; Can the sign of the readout effect differ from the predicted sign?
(push)
(assert (or (and (< (* 3 y) 2) (<= W F))
            (and (= (* 3 y) 2) (distinct W F))
            (and (> (* 3 y) 2) (>= W F))))
(check-sat)
(pop)
; Can either inversion give a wrong F under the supplied responses?
(push)
(assert (or (distinct F (* 8 J)) (distinct F (- (* 2 W) (/ 3 40)))))
(check-sat)
(pop)
; Equal-rate and damage-dependent links agree on C and D. The former
; gives 9/320 false and the latter 9/80 for the specified examples.
(push)
(assert (and (= x (/ 1 4)) (= y x) (= C (/ 13 16)) (= D (/ 1 4))
             (= F (/ 9 320)) (= W (/ 33 640))))
(check-sat)
(pop)
(push)
(assert (and (= x (/ 1 4)) (= y 1) (= C (/ 13 16)) (= D (/ 1 4))
             (= F (/ 9 80)) (= W (/ 3 32))))
(check-sat)
(pop)

; Blind cohort extension. The calibration of the undamaged population
; is C. Here wBlind is the pooled W-only singlet frequency. The common
; retention r acts on every conclusive label, independently of class.
; d is damage fraction and z joint damaged and substituted fraction.
; T is the retained conclusive rate and H the retained damage-label rate.
(declare-const wBlind Real)
(declare-const d1 Real)
(declare-const d2 Real)
(declare-const z1 Real)
(declare-const z2 Real)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const T Real)
(declare-const H Real)
(define-fun cohort ((d Real) (z Real) (r Real)) Bool
  (and (<= 0 z) (<= z d) (<= d 1) (< 0 r) (<= r 1)
       (= wBlind (+ (* C (- 1 d)) (* (/ 1 4) d)))
       (= (* 160 T) (* r (+ 12 (* 15 z))))
       (= (* 160 H) (* r (- (* 12 d) (* 3 z))))))
(assert (cohort d1 z1 r1))
; Can the stated inverse have zero denominator or violate the identity?
(push)
(assert (or (<= (+ (* 3 T) (* 15 H)) 0)
            (distinct (* z1 (+ (* 3 T) (* 15 H)))
                      (- (* 12 d1 T) (* 12 H)))))
(check-sat)
(pop)
; Can two distinct triples fit all observations above the calibration floor?
(assert (cohort d2 z2 r2))
(push)
(assert (> C (/ 1 4)))
(assert (or (distinct d1 d2) (distinct z1 z2) (distinct r1 r2)))
(check-sat)
(pop)
; At the floor a damaged-cohort substitution can be hidden by a
; reduction in retention. The wrong masses 9*r*z/80 differ.
(push)
(assert (and (= C (/ 1 4)) (= wBlind (/ 1 4))
             (= T (/ 1 20)) (= H (/ 1 40))
             (= d1 (/ 1 2)) (= z1 0) (= r1 (/ 2 3))
             (= d2 (/ 11 15)) (= z2 (/ 4 15)) (= r2 (/ 1 2))
             (= (* (/ 9 80) r1 z1) 0)
             (= (* (/ 9 80) r2 z2) (/ 3 200))))
(check-sat)
(pop)
